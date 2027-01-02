from django.db import transaction
from django.db.models import Count, Max, Q
from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework import generics, permissions, status
from rest_framework.exceptions import PermissionDenied, ValidationError
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView

from .models import (
    AdminAction, Attempt, Category, Choice, Course, Enrollment, Lesson, LessonImage, LessonProgress, Question, Quiz,
)
from .permissions import IsInstructor, IsStudent
from .serializers import (
    AttemptSerializer, BuilderQuizSerializer, CategorySerializer, CourseListSerializer,
    InstructorCourseSerializer, InstructorLessonSerializer, InstructorUnitSerializer,
    LessonImageSerializer, MeSerializer, MyCourseSerializer, QuestionImageSerializer,
    QuizStudentSerializer, RegisterSerializer, display_name,
)


# ---------- Helpers ----------

def log(request, action, target):
    """Write one line to the Admin's activity log."""
    AdminAction.objects.create(actor=request.user, action=action, target=str(target)[:200])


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


def best_attempts(attempts):
    """
    Each student's best try at each quiz, in lesson order:
    {student_id: [{"quiz_id", "quiz_title", "lesson_title", "course_id", "best_score", "total", "attempts"}]}

    "Best" is the highest percentage. The score and total come from that same
    attempt, so they stay right when the quiz gets more or fewer questions later.
    """
    rows = attempts.order_by(
        'quiz__lesson__unit__order', 'quiz__lesson__order', 'quiz_id', '-taken_at',
    ).values(
        'student_id', 'quiz_id', 'quiz__title', 'quiz__lesson__title', 'quiz__lesson__course', 'score', 'total',
    )
    best = {}
    for row in rows:
        entry = best.setdefault((row['student_id'], row['quiz_id']), {
            'quiz_id': row['quiz_id'],
            'quiz_title': row['quiz__title'],
            'lesson_title': row['quiz__lesson__title'],
            'course_id': row['quiz__lesson__course'],
            'best_score': row['score'],
            'total': row['total'],
            'attempts': 0,
        })
        entry['attempts'] += 1
        # score/total > best/best_total, written without dividing
        if row['score'] * entry['total'] > entry['best_score'] * row['total']:
            entry['best_score'], entry['total'] = row['score'], row['total']

    by_student = {}
    for (student_id, _), entry in best.items():
        by_student.setdefault(student_id, []).append(entry)
    return by_student


# ---------- Accounts ----------
# Login and register have an attempt limit (rates in settings.py): after too many
# tries from one address, the server answers "429 Too many requests" for a while.
# That stops a program from guessing passwords thousands of times.

class LoginView(TokenObtainPairView):
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'login'


class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'register'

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
        courses = courses_with_counts().filter(status=Course.Status.PUBLISHED)
        if self.request.query_params.get('featured') == 'true':
            courses = courses.filter(is_featured=True)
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
        course = get_object_or_404(courses_with_counts().filter(status=Course.Status.PUBLISHED), pk=pk)
        data = CourseListSerializer(course).data
        data['units'] = build_curriculum(course, lambda lesson: {})
        # None for visitors, True/False for logged-in users
        data['is_enrolled'] = is_enrolled(request.user, course) if request.user.is_authenticated else None
        return Response(data)


# ---------- Students ----------

class EnrollView(APIView):
    permission_classes = [IsStudent]

    def post(self, request, pk):
        course = get_object_or_404(Course, pk=pk, status=Course.Status.PUBLISHED)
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

        # Saving a quiz in the builder replaces its questions. If that happened while the
        # student was answering, their question ids are gone: don't score that as 0.
        current_ids = {str(pk) for pk in quiz.questions.values_list('id', flat=True)}
        if any(question_id not in current_ids for question_id in answers):
            return Response({
                'detail': 'The instructor changed this quiz while you were taking it. '
                          'Load the new questions and try again. This try was not counted.',
                'quiz_changed': True,
            }, status=status.HTTP_409_CONFLICT)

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


# ---------- Instructors ----------
# Every view finds courses through instructor_courses(), so an instructor can
# only ever reach their own courses (anything else is "404 not found").

def instructor_courses(user):
    """The Admin manages every course; an instructor only their own."""
    courses = Course.objects.select_related('category', 'instructor').annotate(
        unit_count=Count('units', distinct=True),
        lesson_count=Count('lessons', distinct=True),
        student_count=Count('enrollments', distinct=True),
    )
    return courses if user.is_superuser else courses.filter(instructor=user)


def next_order(items):
    """The order number that puts a new item at the end."""
    return (items.aggregate(Max('order'))['order__max'] or 0) + 1


class InstructorCourseMixin:
    """For addresses like instructor/courses/<pk>/...: loads that course, if it's yours."""

    permission_classes = [IsInstructor]
    pagination_class = None

    def get_course(self):
        if not hasattr(self, '_course'):
            self._course = get_object_or_404(instructor_courses(self.request.user), pk=self.kwargs['pk'])
        return self._course

    def get_serializer_context(self):
        return {**super().get_serializer_context(), 'course': self.get_course()}


class InstructorCourseListView(generics.ListCreateAPIView):
    serializer_class = InstructorCourseSerializer
    permission_classes = [IsInstructor]
    pagination_class = None

    def get_queryset(self):
        return instructor_courses(self.request.user)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        course = serializer.save(instructor=request.user)  # always owned by whoever creates it
        fresh = instructor_courses(request.user).get(pk=course.pk)  # reload to include the counts
        return Response(self.get_serializer(fresh).data, status=status.HTTP_201_CREATED)


class InstructorCourseDetailView(generics.RetrieveUpdateAPIView):
    """GET and PATCH only: courses are never deleted, they are unpublished."""

    serializer_class = InstructorCourseSerializer
    permission_classes = [IsInstructor]
    http_method_names = ['get', 'patch', 'head', 'options']

    def get_queryset(self):
        return instructor_courses(self.request.user)

    def perform_update(self, serializer):
        old_cover = serializer.instance.cover_image.name
        course = serializer.save()
        if old_cover and course.cover_image.name != old_cover:
            course.cover_image.storage.delete(old_cover)  # cover replaced or removed: delete the old file


class InstructorCourseStatusView(InstructorCourseMixin, APIView):
    """
    Body: {"action": "submit" | "withdraw" | "unpublish"}
      submit:    Draft -> Pending (the Admin then approves or sends it back).
                 The Admin's own courses skip the review and publish at once.
      withdraw:  Pending -> Draft
      unpublish: Published -> Draft (always allowed: hiding a course is safe)
    """

    MOVES = {
        'submit': Course.Status.DRAFT,
        'withdraw': Course.Status.PENDING,
        'unpublish': Course.Status.PUBLISHED,
    }
    # What the activity log says when the Admin does it
    ADMIN_LOG = {
        'submit': 'published course',
        'withdraw': 'withdrew course from review',
        'unpublish': 'unpublished course',
    }

    def post(self, request, pk):
        course = self.get_course()
        action = request.data.get('action')
        if action not in self.MOVES:
            raise ValidationError({'action': 'Use "submit", "withdraw" or "unpublish".'})
        if course.status != self.MOVES[action]:
            raise ValidationError({'detail': f'You can\'t {action} a course that is "{course.get_status_display()}".'})

        if action == 'submit':
            if not course.lessons.exists():
                raise ValidationError({'detail': 'Add at least one lesson before sending the course for review.'})
            if request.user.is_superuser:
                course.status = Course.Status.PUBLISHED
                course.review_note = ''
            else:
                course.status = Course.Status.PENDING
                course.submitted_at = timezone.now()
        else:
            course.status = Course.Status.DRAFT
            if action == 'unpublish':
                course.is_featured = False  # a hidden course can't be featured on the home page
        course.save()
        if request.user.is_superuser:
            log(request, self.ADMIN_LOG[action], course.title)

        fresh = instructor_courses(request.user).get(pk=course.pk)  # reload to include the counts
        return Response(InstructorCourseSerializer(fresh).data)


class InstructorUnitListView(InstructorCourseMixin, generics.ListCreateAPIView):
    serializer_class = InstructorUnitSerializer

    def get_queryset(self):
        return self.get_course().units.all()

    def perform_create(self, serializer):
        course = self.get_course()
        order = serializer.validated_data.get('order') or next_order(course.units)
        serializer.save(course=course, order=order)


class InstructorUnitDetailView(InstructorCourseMixin, generics.RetrieveUpdateDestroyAPIView):
    """Deleting a unit keeps its lessons; they move to "Other lessons"."""

    serializer_class = InstructorUnitSerializer
    lookup_url_kwarg = 'unit_id'
    http_method_names = ['get', 'patch', 'delete', 'head', 'options']

    def get_queryset(self):
        return self.get_course().units.all()


class InstructorLessonListView(InstructorCourseMixin, generics.ListCreateAPIView):
    serializer_class = InstructorLessonSerializer

    def get_queryset(self):
        return self.get_course().lessons.select_related('quiz').order_by('unit__order', 'order', 'id')

    def perform_create(self, serializer):
        course = self.get_course()
        unit = serializer.validated_data.get('unit')
        # A new lesson goes at the end of its own unit
        order = serializer.validated_data.get('order') or next_order(course.lessons.filter(unit=unit))
        serializer.save(course=course, order=order)


class InstructorLessonDetailView(InstructorCourseMixin, generics.RetrieveUpdateDestroyAPIView):
    serializer_class = InstructorLessonSerializer
    lookup_url_kwarg = 'lesson_id'
    http_method_names = ['get', 'patch', 'delete', 'head', 'options']

    def get_queryset(self):
        return self.get_course().lessons.select_related('quiz')


class InstructorQuizView(InstructorCourseMixin, APIView):
    """
    The quiz builder for one lesson, with the correct answers.
    GET reads it (404 if there's none yet), PUT saves the whole quiz, DELETE removes it.
    PUT replaces all questions, but students' past attempts and scores are kept.
    A question sent with its old id keeps its picture.
    """

    def get_lesson(self):
        return get_object_or_404(Lesson, pk=self.kwargs['lesson_id'], course=self.get_course())

    def get(self, request, pk, lesson_id):
        quiz = get_object_or_404(Quiz.objects.prefetch_related('questions__choices'), lesson=self.get_lesson())
        return Response(BuilderQuizSerializer(quiz).data)

    @transaction.atomic  # all or nothing: never leave a half-saved quiz
    def put(self, request, pk, lesson_id):
        lesson = self.get_lesson()
        serializer = BuilderQuizSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data

        quiz, created = Quiz.objects.update_or_create(lesson=lesson, defaults={'title': data['title']})
        # Remember the pictures before the old questions are replaced
        old_images = {q.id: q.image.name for q in quiz.questions.all() if q.image}
        quiz.questions.all().delete()
        for question_data in data['questions']:
            question = Question.objects.create(
                quiz=quiz,
                text=question_data['text'],
                image=old_images.get(question_data.get('id'), ''),
            )
            Choice.objects.bulk_create(
                Choice(question=question, text=c['text'], is_correct=c.get('is_correct', False))
                for c in question_data['choices']
            )

        quiz = Quiz.objects.prefetch_related('questions__choices').get(pk=quiz.pk)
        return Response(
            BuilderQuizSerializer(quiz).data,
            status=status.HTTP_201_CREATED if created else status.HTTP_200_OK,
        )

    def delete(self, request, pk, lesson_id):
        quiz = get_object_or_404(Quiz, lesson=self.get_lesson())
        quiz.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class InstructorQuestionImageView(InstructorCourseMixin, APIView):
    """PUT uploads a question's picture (multipart, file field "image"); DELETE removes it."""

    def get_question(self):
        return get_object_or_404(
            Question,
            pk=self.kwargs['question_id'],
            quiz__lesson_id=self.kwargs['lesson_id'],
            quiz__lesson__course=self.get_course(),
        )

    def put(self, request, pk, lesson_id, question_id):
        question = self.get_question()
        serializer = QuestionImageSerializer(question, data=request.data)
        serializer.is_valid(raise_exception=True)
        question.image.delete(save=False)  # replace: remove the old file, if any
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk, lesson_id, question_id):
        question = self.get_question()
        question.image.delete(save=False)  # also removes the file from media/
        question.image = ''
        question.save(update_fields=['image'])
        return Response(status=status.HTTP_204_NO_CONTENT)


class InstructorLessonImageListView(InstructorCourseMixin, generics.ListCreateAPIView):
    """A lesson's pictures. POST uploads one and returns its Markdown snippet."""

    serializer_class = LessonImageSerializer

    def get_lesson(self):
        return get_object_or_404(Lesson, pk=self.kwargs['lesson_id'], course=self.get_course())

    def get_queryset(self):
        return self.get_lesson().images.all()

    def perform_create(self, serializer):
        serializer.save(lesson=self.get_lesson())


class InstructorLessonImageDetailView(InstructorCourseMixin, generics.DestroyAPIView):
    def get_queryset(self):
        return LessonImage.objects.filter(
            lesson_id=self.kwargs['lesson_id'], lesson__course=self.get_course()
        )

    def get_object(self):
        return get_object_or_404(self.get_queryset(), pk=self.kwargs['image_id'])

    def perform_destroy(self, instance):
        instance.image.delete(save=False)  # also removes the file from media/
        instance.delete()


class InstructorStudentsView(InstructorCourseMixin, APIView):
    """Everyone enrolled in the course, with their progress and best quiz scores."""

    def get(self, request, pk):
        course = self.get_course()
        lesson_count = course.lessons.count()
        enrollments = course.enrollments.select_related('student').order_by('enrolled_at')

        completed = dict(
            LessonProgress.objects.filter(lesson__course=course)
            .values_list('student_id').annotate(n=Count('id'))
        )
        quizzes_by_student = best_attempts(Attempt.objects.filter(quiz__lesson__course=course))

        students = []
        for enrollment in enrollments:
            student = enrollment.student
            done = completed.get(student.id, 0)
            students.append({
                'id': student.id,
                'username': student.username,
                'name': display_name(student),
                'email': student.email,
                'enrolled_at': enrollment.enrolled_at,
                'completed_count': done,
                'progress': round(100 * done / lesson_count) if lesson_count else 0,
                'quizzes': quizzes_by_student.get(student.id, []),
            })

        return Response({
            'course_id': course.id,
            'course_title': course.title,
            'lesson_count': lesson_count,
            'students': students,
        })
