from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from . import admin_api, views

# Everything here starts with /api/ (see learn_online/urls.py)
urlpatterns = [
    # Accounts
    path('auth/register/', views.RegisterView.as_view(), name='register'),
    path('auth/login/', views.LoginView.as_view(), name='login'),  # with an attempt limit
    path('auth/refresh/', TokenRefreshView.as_view(), name='token-refresh'),
    path('me/', views.MeView.as_view(), name='me'),  # NOT under auth/: api.js skips the token there

    # Public
    path('categories/', views.CategoryListView.as_view(), name='category-list'),
    path('courses/', views.CourseListView.as_view(), name='course-list'),
    path('courses/<int:pk>/', views.CourseDetailView.as_view(), name='course-detail'),

    # Students
    path('courses/<int:pk>/enroll/', views.EnrollView.as_view(), name='course-enroll'),
    path('my-courses/', views.MyCoursesView.as_view(), name='my-courses'),
    path('courses/<int:pk>/learn/', views.CourseLearnView.as_view(), name='course-learn'),
    path('courses/<int:pk>/lessons/<int:lesson_id>/complete/', views.LessonCompleteView.as_view(), name='lesson-complete'),
    path('courses/<int:pk>/lessons/<int:lesson_id>/quiz/', views.LessonQuizView.as_view(), name='lesson-quiz'),
    path('courses/<int:pk>/lessons/<int:lesson_id>/quiz/submit/', views.LessonQuizSubmitView.as_view(), name='lesson-quiz-submit'),
    path('my-attempts/', views.MyAttemptsView.as_view(), name='my-attempts'),

    # Instructors (their own courses only; the Admin sees all)
    path('instructor/courses/', views.InstructorCourseListView.as_view(), name='instructor-courses'),
    path('instructor/courses/<int:pk>/', views.InstructorCourseDetailView.as_view(), name='instructor-course-detail'),
    path('instructor/courses/<int:pk>/status/', views.InstructorCourseStatusView.as_view(), name='instructor-course-status'),
    path('instructor/courses/<int:pk>/units/', views.InstructorUnitListView.as_view(), name='instructor-units'),
    path('instructor/courses/<int:pk>/units/<int:unit_id>/', views.InstructorUnitDetailView.as_view(), name='instructor-unit-detail'),
    path('instructor/courses/<int:pk>/lessons/', views.InstructorLessonListView.as_view(), name='instructor-lessons'),
    path('instructor/courses/<int:pk>/lessons/<int:lesson_id>/', views.InstructorLessonDetailView.as_view(), name='instructor-lesson-detail'),
    path('instructor/courses/<int:pk>/lessons/<int:lesson_id>/images/', views.InstructorLessonImageListView.as_view(), name='instructor-lesson-images'),
    path('instructor/courses/<int:pk>/lessons/<int:lesson_id>/images/<int:image_id>/', views.InstructorLessonImageDetailView.as_view(), name='instructor-lesson-image-detail'),
    path('instructor/courses/<int:pk>/lessons/<int:lesson_id>/quiz/', views.InstructorQuizView.as_view(), name='instructor-quiz'),
    path('instructor/courses/<int:pk>/lessons/<int:lesson_id>/quiz/questions/<int:question_id>/image/', views.InstructorQuestionImageView.as_view(), name='instructor-question-image'),
    path('instructor/courses/<int:pk>/students/', views.InstructorStudentsView.as_view(), name='instructor-students'),

    # Admin panel (the Admin only; every change goes into the activity log)
    path('admin/stats/', admin_api.AdminStatsView.as_view(), name='admin-stats'),
    path('admin/users/', admin_api.AdminUserListView.as_view(), name='admin-users'),
    path('admin/users/<int:pk>/', admin_api.AdminUserDetailView.as_view(), name='admin-user-detail'),
    path('admin/enrollments/<int:pk>/', admin_api.AdminEnrollmentDeleteView.as_view(), name='admin-enrollment-delete'),
    path('admin/courses/', admin_api.AdminCourseListView.as_view(), name='admin-courses'),
    path('admin/courses/<int:pk>/', admin_api.AdminCourseDetailView.as_view(), name='admin-course-detail'),
    path('admin/courses/<int:pk>/review/', admin_api.AdminCourseReviewView.as_view(), name='admin-course-review'),
    path('admin/categories/', admin_api.AdminCategoryListView.as_view(), name='admin-categories'),
    path('admin/categories/<int:pk>/', admin_api.AdminCategoryDetailView.as_view(), name='admin-category-detail'),
    path('admin/activity/', admin_api.AdminActivityView.as_view(), name='admin-activity'),
]
