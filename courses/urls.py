from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from . import views

# Everything here starts with /api/ (see learn_online/urls.py)
urlpatterns = [
    # Accounts
    path('auth/register/', views.RegisterView.as_view(), name='register'),
    path('auth/login/', TokenObtainPairView.as_view(), name='login'),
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
    path('instructor/courses/<int:pk>/units/', views.InstructorUnitListView.as_view(), name='instructor-units'),
    path('instructor/courses/<int:pk>/units/<int:unit_id>/', views.InstructorUnitDetailView.as_view(), name='instructor-unit-detail'),
    path('instructor/courses/<int:pk>/lessons/', views.InstructorLessonListView.as_view(), name='instructor-lessons'),
    path('instructor/courses/<int:pk>/lessons/<int:lesson_id>/', views.InstructorLessonDetailView.as_view(), name='instructor-lesson-detail'),
    path('instructor/courses/<int:pk>/lessons/<int:lesson_id>/images/', views.InstructorLessonImageListView.as_view(), name='instructor-lesson-images'),
    path('instructor/courses/<int:pk>/lessons/<int:lesson_id>/images/<int:image_id>/', views.InstructorLessonImageDetailView.as_view(), name='instructor-lesson-image-detail'),
    path('instructor/courses/<int:pk>/lessons/<int:lesson_id>/quiz/', views.InstructorQuizView.as_view(), name='instructor-quiz'),
    path('instructor/courses/<int:pk>/lessons/<int:lesson_id>/quiz/questions/<int:question_id>/image/', views.InstructorQuestionImageView.as_view(), name='instructor-question-image'),
    path('instructor/courses/<int:pk>/students/', views.InstructorStudentsView.as_view(), name='instructor-students'),
]
