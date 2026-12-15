from django.db.models import Count, Q
from django.shortcuts import get_object_or_404
from rest_framework import generics, permissions, status
from rest_framework.exceptions import PermissionDenied, ValidationError
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Attempt, Category, Course, Enrollment, Lesson, LessonProgress, Quiz
from .permissions import IsStudent
from .serializers import (
    AttemptSerializer, CategorySerializer, CourseListSerializer, MeSerializer,
    MyCourseSerializer, QuizStudentSerializer, RegisterSerializer,
)


# ---------- Helpers ----------

def courses_with_counts():
    """Courses with their category and instructor loaded, plus a lesson_count."""
    return Course.objects.select_related('category', 'instructor').annotate(
        lesson_count=Count('lessons', distinct=True)
    )


def build_curriculum(course, lesson_fields):
    """
    Group a course's lessons under their units and number them 1.1, 1.2, 2.1, ...

    lesson_fields(lesson) returns the extra details each lesson should include,
    so the public page can show titles only and the course player can add content.
    Lessons whose unit was deleted go into an "Other lessons" group at the end.
    """
    lessons = list(course.lessons.select_related('quiz').order_by('order', 'id'))
    units = []
    for unit_number, unit in enumerate(course.units.all(), start=1):
        unit_lessons = [lesson for lesson in lessons if lesson.unit_id == unit.id]
        units.append({
            'id': unit.id,
            'number': unit_number,
            'title': unit.title,
            'lessons': [
                {'id': lesson.id, 'number': f'{unit_number}.{n}', 'title': lesson.title, **lesson_fields(lesson)}
                for n, lesson in enumerate(unit_lessons, start=1)
            ],
        })

    loose = [lesson for lesson in lessons if lesson.unit_id is None]
    if loose:
        units.append({
            'id': None,
            'number': None,
            'title': 'Other lessons',
            'lessons': [
                {'id': lesson.id, 'number': None, 'title': lesson.title, **lesson_fields(lesson)}
                for lesson in loose
            ],
        })
    return units


def is_enrolled(user, course):
    return user.is_authenticated and Enrollment.objects.filter(student=user, course=course).exists()


def get_enrolled_course(request, course_id):
    """
    The course, if this student is enrolled. Enrolled students keep access even if
    the instructor later unpublishes the course, so their progress isn't lost.
    """
    course = get_object_or_404(Course, pk=course_id)
    if not is_enrolled(request.user, course):
        raise PermissionDenied('You are not enrolled in this course.')
    return course


def get_enrolled_lesson(request, course_id, lesson_id):
    course = get_enrolled_course(request, course_id)
    return get_object_or_404(Lesson, pk=lesson_id, course=course)


def score_answers(quiz, answers):
    """
    Count correct answers. answers looks like {"questionId": choiceId}.
    Unanswered or invalid answers count as wrong, and a choice only counts
    if it is a correct choice of that same question.
    """
    questions = quiz.questions.prefetch_related('choices')
    score = 0
    for question in questions:
        correct_ids = {choice.id for choice in question.choices.all() if choice.is_correct}
        try:
            chosen_id = int(answers.get(str(question.id)))
        except (TypeError, ValueError):
            continue
        if chosen_id in correct_ids:
            score += 1
    return score, len(questions)


# ---------- Accounts ----------

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(MeSerializer(user).data, status=status.HTTP_201_CREATED)


class MeView(APIView):
    """Who is logged in, and their role. Lives at /api/me/, not under /api/auth/."""

    def get(self, request):
        return Response(MeSerializer(request.user).data)


# ---------- Public ----------

class CategoryListView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = None


class CourseListView(generics.ListAPIView):
    """Published courses. Optional ?search=word and ?category=<id>."""

    serializer_class = CourseListSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        courses = courses_with_counts().filter(is_published=True)
        search = self.request.query_params.get('search', '').strip()
        if search:
            courses = courses.filter(Q(title__icontains=search) | Q(description__icontains=search))
        category = self.request.query_params.get('category', '').strip()
        if category.isdigit():
            courses = courses.filter(category_id=category)
        return courses


class CourseDetailView(APIView):
    """A published course with its curriculum (titles only, never lesson content)."""

    permission_classes = [permissions.AllowAny]

    def get(self, request, pk):
        course = get_object_or_404(courses_with_counts().filter(is_published=True), pk=pk)
        data = CourseListSerializer(course).data
        data['units'] = build_curriculum(course, lambda lesson: {})
        # None for visitors, True/False for logged-in users
        data['is_enrolled'] = is_enrolled(request.user, course) if request.user.is_authenticated else None
        return Response(data)


# ---------- Students ----------

class EnrollView(APIView):
    permission_classes = [IsStudent]

    def post(self, request, pk):
        course = get_object_or_404(Course, pk=pk, is_published=True)
        _, created = Enrollment.objects.get_or_create(student=request.user, course=course)
        return Response(
            {'enrolled': True},
            status=status.HTTP_201_CREATED if created else status.HTTP_200_OK,
        )


class MyCoursesView(generics.ListAPIView):
    serializer_class = MyCourseSerializer
    permission_classes = [IsStudent]
    pagination_class = None

    def get_queryset(self):
        user = self.request.user
        return courses_with_counts().filter(enrollments__student=user).annotate(
            completed_count=Count('lessons__progress', filter=Q(lessons__progress__student=user), distinct=True)
        )


class CourseLearnView(APIView):
    """The course player: units, and lessons with content, completion and quiz info."""

    permission_classes = [IsStudent]

    def get(self, request, pk):
        course = get_enrolled_course(request, pk)
        completed_ids = set(
            LessonProgress.objects.filter(student=request.user, lesson__course=course)
            .values_list('lesson_id', flat=True)
        )

        def lesson_fields(lesson):
            quiz = getattr(lesson, 'quiz', None)
            return {
                'content': lesson.content,
                'completed': lesson.id in completed_ids,
                'quiz': {'id': quiz.id, 'title': quiz.title} if quiz else None,
            }

        units = build_curriculum(course, lesson_fields)
        lesson_count = sum(len(unit['lessons']) for unit in units)
        return Response({
            'id': course.id,
            'title': course.title,
            'units': units,
            'lesson_count': lesson_count,
            'completed_count': len(completed_ids),
        })


class LessonCompleteView(APIView):
    """POST marks a lesson complete; DELETE undoes it."""

    permission_classes = [IsStudent]

    def post(self, request, pk, lesson_id):
        lesson = get_enrolled_lesson(request, pk, lesson_id)
        LessonProgress.objects.get_or_create(student=request.user, lesson=lesson)
        return Response({'completed': True})

    def delete(self, request, pk, lesson_id):
        lesson = get_enrolled_lesson(request, pk, lesson_id)
        LessonProgress.objects.filter(student=request.user, lesson=lesson).delete()
        return Response({'completed': False})


class LessonQuizView(APIView):
    """A lesson's quiz: questions and choices, without the correct answers."""

    permission_classes = [IsStudent]

    def get(self, request, pk, lesson_id):
        lesson = get_enrolled_lesson(request, pk, lesson_id)
        quiz = get_object_or_404(Quiz.objects.prefetch_related('questions__choices'), lesson=lesson)
        return Response(QuizStudentSerializer(quiz).data)


class LessonQuizSubmitView(APIView):
    """Body: {"answers": {"questionId": choiceId}}. Scores it and saves an Attempt."""

    permission_classes = [IsStudent]

    def post(self, request, pk, lesson_id):
        lesson = get_enrolled_lesson(request, pk, lesson_id)
        quiz = get_object_or_404(Quiz, lesson=lesson)

        answers = request.data.get('answers')
        if not isinstance(answers, dict):
            raise ValidationError({'answers': 'Send answers as {"questionId": choiceId}.'})

        score, total = score_answers(quiz, answers)
        if total == 0:
            raise ValidationError({'detail': 'This quiz has no questions yet.'})
        Attempt.objects.create(student=request.user, quiz=quiz, score=score, total=total)
        return Response({'score': score, 'total': total}, status=status.HTTP_201_CREATED)


class MyAttemptsView(generics.ListAPIView):
    serializer_class = AttemptSerializer
    permission_classes = [IsStudent]
    pagination_class = None

    def get_queryset(self):
        return Attempt.objects.filter(student=self.request.user).select_related('quiz__lesson__course')
