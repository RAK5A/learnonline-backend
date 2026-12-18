"""
The admin panel's API: everything under /api/admin/. Only the Admin (superuser)
can use it, and every change is written to the activity log (AdminAction).

The safety rules (see CLAUDE.md, "Admin panel") are checked here on the server,
so they hold even if someone sends requests without using the website.
"""
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.db import transaction
from django.db.models import Avg, Count, ExpressionWrapper, F, FloatField, Max, Q
from django.shortcuts import get_object_or_404
from rest_framework import generics, serializers, status
from rest_framework.exceptions import ValidationError
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import AdminAction, Attempt, Category, Course, Enrollment, LessonProgress
from .permissions import IsAdmin, get_role
from .serializers import (
    AdminActionSerializer, AdminCategorySerializer, AdminCourseSerializer, AdminUserSerializer,
    CreateInstructorSerializer, display_name,
)

User = get_user_model()


def log(request, action, target):
    """Write one line to the activity log."""
    AdminAction.objects.create(actor=request.user, action=action, target=str(target)[:200])


class TwentyPerPage(PageNumberPagination):
    """Lists answer {"count", "next", "previous", "results"}; ask for more with ?page=2."""

    page_size = 20


class AdminOnly:
    permission_classes = [IsAdmin]


# ---------- Stats ----------

class AdminStatsView(AdminOnly, APIView):
    def get(self, request):
        students = User.objects.filter(groups__name='Student', is_superuser=False).exclude(groups__name='Instructor')
        instructors = User.objects.filter(groups__name='Instructor', is_superuser=False)
        by_status = dict(Course.objects.values_list('status').annotate(n=Count('id')))

        # Per course: average progress of its students, and average quiz score
        courses = admin_courses()
        # Completed lessons by students who are enrolled in that lesson's course
        done_rows = dict(
            LessonProgress.objects.filter(student__enrollments__course=F('lesson__course'))
            .values_list('lesson__course').annotate(n=Count('id'))
        )
        avg_scores = dict(
            Attempt.objects.values_list('quiz__lesson__course').annotate(
                avg=Avg(ExpressionWrapper(F('score') * 100.0 / F('total'), output_field=FloatField()))
            )
        )
        course_stats = []
        for course in courses:
            possible = course.student_count * course.lesson_count
            avg_score = avg_scores.get(course.id)
            course_stats.append({
                'id': course.id,
                'title': course.title,
                'status': course.status,
                'instructor_name': display_name(course.instructor),
                'students': course.student_count,
                'lessons': course.lesson_count,
                'avg_progress': round(100 * done_rows.get(course.id, 0) / possible) if possible else 0,
                'avg_score': round(avg_score) if avg_score is not None else None,
            })
        course_stats.sort(key=lambda c: c['students'], reverse=True)

        recent = User.objects.order_by('-date_joined')[:5]
        return Response({
            'totals': {
                'students': students.distinct().count(),
                'instructors': instructors.distinct().count(),
                'courses': sum(by_status.values()),
                'published': by_status.get(Course.Status.PUBLISHED, 0),
                'pending': by_status.get(Course.Status.PENDING, 0),
                'drafts': by_status.get(Course.Status.DRAFT, 0),
                'enrollments': Enrollment.objects.count(),
                'quiz_attempts': Attempt.objects.count(),
            },
            'recent_signups': [
                {'id': u.id, 'username': u.username, 'name': display_name(u), 'role': get_role(u), 'date_joined': u.date_joined}
                for u in recent
            ],
            'courses': course_stats,
        })


# ---------- Users ----------

def users_with_counts():
    return User.objects.annotate(
        enrollment_count=Count('enrollments', distinct=True),
        course_count=Count('courses_taught', distinct=True),
    ).order_by('-date_joined')


class AdminUserListView(AdminOnly, generics.ListCreateAPIView):
    """
    GET: ?search=word, ?role=student|instructor|admin, ?active=true|false, 20 per page.
    POST: create an instructor account (username, email, password, optional names).
    """

    pagination_class = TwentyPerPage

    def get_serializer_class(self):
        return CreateInstructorSerializer if self.request.method == 'POST' else AdminUserSerializer

    def get_queryset(self):
        users = users_with_counts()
        params = self.request.query_params
        search = params.get('search', '').strip()
        if search:
            users = users.filter(
                Q(username__icontains=search) | Q(email__icontains=search)
                | Q(first_name__icontains=search) | Q(last_name__icontains=search)
            )
        role = params.get('role')
        if role == 'admin':
            users = users.filter(is_superuser=True)
        elif role == 'instructor':
            users = users.filter(is_superuser=False, groups__name='Instructor')
        elif role == 'student':
            users = users.filter(is_superuser=False).exclude(groups__name='Instructor')
        active = params.get('active')
        if active in ('true', 'false'):
            users = users.filter(is_active=active == 'true')
        return users

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        log(request, 'created instructor account', user.username)
        return Response(AdminUserSerializer(users_with_counts().get(pk=user.pk)).data, status=status.HTTP_201_CREATED)


class AdminUserDetailView(AdminOnly, APIView):
    """
    GET: the user, plus their enrollments (with progress and best quiz scores)
         and the courses they teach.
    PATCH: {"role": "student" | "instructor"} and/or {"is_active": true | false}.
           Upgrading a student who is enrolled somewhere also needs "confirm": true;
           without it the answer is 409 with needs_confirmation.
    """

    def get(self, request, pk):
        user = get_object_or_404(users_with_counts(), pk=pk)
        return Response(self.details(user))

    def details(self, user):
        data = AdminUserSerializer(user).data

        done = dict(
            LessonProgress.objects.filter(student=user)
            .values_list('lesson__course').annotate(n=Count('id'))
        )
        quizzes = {}
        rows = (
            Attempt.objects.filter(student=user)
            .values('quiz__lesson__course', 'quiz__lesson__title')
            .annotate(best_score=Max('score'), total=Max('total'), attempts=Count('id'))
            .order_by('quiz__lesson__unit__order', 'quiz__lesson__order')
        )
        for row in rows:
            quizzes.setdefault(row['quiz__lesson__course'], []).append({
                'lesson_title': row['quiz__lesson__title'],
                'best_score': row['best_score'],
                'total': row['total'],
                'attempts': row['attempts'],
            })

        enrollments = user.enrollments.select_related('course').annotate(
            lesson_count=Count('course__lessons', distinct=True)
        ).order_by('-enrolled_at')
        data['enrollments'] = [
            {
                'id': e.id,  # the enrollment's id, for "remove from course"
                'course_id': e.course_id,
                'course_title': e.course.title,
                'enrolled_at': e.enrolled_at,
                'completed_count': done.get(e.course_id, 0),
                'lesson_count': e.lesson_count,
                'progress': round(100 * done.get(e.course_id, 0) / e.lesson_count) if e.lesson_count else 0,
                'quizzes': quizzes.get(e.course_id, []),
            }
            for e in enrollments
        ]
        data['courses'] = [
            {'id': c.id, 'title': c.title, 'status': c.status, 'student_count': c.student_count}
            for c in user.courses_taught.annotate(student_count=Count('enrollments')).order_by('title')
        ]
        return data

    @transaction.atomic
    def patch(self, request, pk):
        user = get_object_or_404(User, pk=pk)
        # Safety rules 1 and 2
        if user == request.user:
            raise ValidationError({'detail': "You can't change your own account here."})
        if user.is_superuser:
            raise ValidationError({'detail': 'Admin accounts are managed with Django (createsuperuser), not here.'})

        role = request.data.get('role')
        if role is not None and role != get_role(user):
            if role not in ('student', 'instructor'):
                raise ValidationError({'role': 'Choose "student" or "instructor".'})
            if role == 'student':
                # Safety rule 3: their courses would have nobody to edit them
                teaching = user.courses_taught.count()
                if teaching:
                    raise ValidationError({'detail': (
                        f'{user.username} still teaches {teaching} course(s). '
                        'Give them to another instructor first.'
                    )})
            else:
                # Safety rule 4: instructors can't open the course player
                enrolled = user.enrollments.count()
                if enrolled and not request.data.get('confirm'):
                    return Response({
                        'detail': (
                            f'{user.username} is enrolled in {enrolled} course(s). As an instructor they '
                            "can't open the course player any more (their records are kept)."
                        ),
                        'needs_confirmation': True,
                    }, status=status.HTTP_409_CONFLICT)

            user.groups.remove(*Group.objects.filter(name__in=['Student', 'Instructor']))
            user.groups.add(Group.objects.get_or_create(name=role.title())[0])
            user.is_staff = role == 'instructor'  # instructors may use the Django admin as a fallback
            user.save(update_fields=['is_staff'])
            log(request, f'changed role to {role.title()}', user.username)

        if 'is_active' in request.data:
            # Safety rule 5: accounts are switched off, never deleted.
            # simplejwt refuses tokens of inactive users, so this works at once.
            is_active = serializers.BooleanField().to_internal_value(request.data['is_active'])
            if is_active != user.is_active:
                user.is_active = is_active
                user.save(update_fields=['is_active'])
                log(request, 'reactivated account' if is_active else 'deactivated account', user.username)

        return Response(self.details(users_with_counts().get(pk=pk)))


class AdminEnrollmentDeleteView(AdminOnly, APIView):
    """Remove a student from a course. Their lesson progress and quiz attempts are kept."""

    def delete(self, request, pk):
        enrollment = get_object_or_404(Enrollment.objects.select_related('student', 'course'), pk=pk)
        log(request, f'removed from course "{enrollment.course.title}"', enrollment.student.username)
        enrollment.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ---------- Courses ----------

def admin_courses():
    return Course.objects.select_related('category', 'instructor').annotate(
        lesson_count=Count('lessons', distinct=True),
        student_count=Count('enrollments', distinct=True),
    )


class AdminCourseListView(AdminOnly, generics.ListAPIView):
    """Every course. ?status=pending shows the ones waiting for review, oldest request first."""

    serializer_class = AdminCourseSerializer
    pagination_class = None

    def get_queryset(self):
        courses = admin_courses()
        wanted = self.request.query_params.get('status')
        if wanted in Course.Status.values:
            courses = courses.filter(status=wanted)
        if wanted == Course.Status.PENDING:
            courses = courses.order_by('submitted_at')
        return courses


class AdminCourseDetailView(AdminOnly, generics.RetrieveUpdateAPIView):
    """PATCH: instructor (give the course to someone else), is_featured, or status draft/published."""

    serializer_class = AdminCourseSerializer
    http_method_names = ['get', 'patch', 'head', 'options']

    def get_queryset(self):
        return admin_courses()

    def perform_update(self, serializer):
        old = serializer.instance
        before = (old.instructor_id, old.status, old.is_featured)
        data = serializer.validated_data

        if data.get('status') == Course.Status.DRAFT:
            data['is_featured'] = False  # a hidden course can't be featured
        new_status = data.get('status', old.status)
        if data.get('is_featured') and new_status != Course.Status.PUBLISHED:
            raise ValidationError({'is_featured': 'Only published courses can be featured.'})
        if new_status == Course.Status.PUBLISHED:
            data['review_note'] = ''

        course = serializer.save()
        if course.instructor_id != before[0]:
            log(request=self.request, action=f'gave course to {course.instructor.username}', target=course.title)
        if course.status != before[1]:
            log(self.request, 'published course' if course.is_published else 'unpublished course', course.title)
        if course.is_featured != before[2]:
            log(self.request, 'featured course' if course.is_featured else 'unfeatured course', course.title)


class AdminCourseReviewView(AdminOnly, APIView):
    """
    Body: {"decision": "approve"} publishes a pending course.
          {"decision": "reject", "note": "Lesson 2.1 is empty"} sends it back to Draft;
          the instructor sees the note in their editor. A note is required.
    """

    def post(self, request, pk):
        course = get_object_or_404(Course, pk=pk)
        if course.status != Course.Status.PENDING:
            raise ValidationError({'detail': 'Only courses waiting for review can be approved or sent back.'})

        decision = request.data.get('decision')
        if decision == 'approve':
            course.status = Course.Status.PUBLISHED
            course.review_note = ''
            log(request, 'approved course', course.title)
        elif decision == 'reject':
            note = str(request.data.get('note', '')).strip()
            if not note:
                raise ValidationError({'note': 'Tell the instructor what to fix.'})
            course.status = Course.Status.DRAFT
            course.review_note = note
            log(request, 'sent back course', f'{course.title}: {note}')
        else:
            raise ValidationError({'decision': 'Use "approve" or "reject".'})

        course.save(update_fields=['status', 'review_note'])
        return Response(AdminCourseSerializer(admin_courses().get(pk=pk)).data)


# ---------- Categories ----------

def categories_with_counts():
    return Category.objects.annotate(course_count=Count('courses'))


class AdminCategoryListView(AdminOnly, generics.ListCreateAPIView):
    serializer_class = AdminCategorySerializer
    pagination_class = None

    def get_queryset(self):
        return categories_with_counts()

    def perform_create(self, serializer):
        category = serializer.save()
        category.course_count = 0
        log(self.request, 'created category', category.name)


class AdminCategoryDetailView(AdminOnly, generics.RetrieveUpdateDestroyAPIView):
    serializer_class = AdminCategorySerializer
    http_method_names = ['get', 'patch', 'delete', 'head', 'options']

    def get_queryset(self):
        return categories_with_counts()

    def perform_update(self, serializer):
        old_name = serializer.instance.name
        category = serializer.save()
        if category.name != old_name:
            log(self.request, 'renamed category', f'{old_name} -> {category.name}')

    def perform_destroy(self, category):
        # Safety rule 6: the model's PROTECT would refuse anyway; this gives a clear message
        used_by = category.courses.count()
        if used_by:
            raise ValidationError({'detail': (
                f'{used_by} course(s) use "{category.name}". Move them to another category first.'
            )})
        log(self.request, 'deleted category', category.name)
        category.delete()


# ---------- Activity log ----------

class AdminActivityView(AdminOnly, generics.ListAPIView):
    serializer_class = AdminActionSerializer
    pagination_class = TwentyPerPage

    def get_queryset(self):
        return AdminAction.objects.select_related('actor')
