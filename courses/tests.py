from io import StringIO

from django.contrib.auth import get_user_model
from django.core.management import call_command
from rest_framework.test import APITestCase

from .models import Choice, Course, Enrollment, Lesson, LessonProgress, Unit

User = get_user_model()


class ApiTests(APITestCase):
    """Run with: python manage.py test"""

    @classmethod
    def setUpTestData(cls):
        call_command('seed_demo', stdout=StringIO())  # StringIO hides the command's messages
        cls.student = User.objects.get(username='demo_student')
        cls.instructor = User.objects.get(username='demo_instructor')
        cls.course = Course.objects.get(title='Python Basics')
        cls.lesson = Lesson.objects.filter(course=cls.course).order_by('unit__order', 'order').first()

    def login(self, username, password='demo12345'):
        response = self.client.post('/api/auth/login/', {'username': username, 'password': password})
        self.assertEqual(response.status_code, 200)
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {response.data['access']}")

    def enroll(self):
        Enrollment.objects.create(student=self.student, course=self.course)

    # ---------- Accounts ----------

    def test_register_makes_a_student_who_can_log_in(self):
        response = self.client.post('/api/auth/register/', {
            'username': 'sokha', 'email': 'sokha@example.com', 'password': 'a-Strong-pass-123',
        })
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data['role'], 'student')
        self.assertNotIn('password', response.data)
        self.login('sokha', 'a-Strong-pass-123')
        self.assertEqual(self.client.get('/api/me/').data['username'], 'sokha')

    def test_register_rejects_weak_password_and_taken_username(self):
        response = self.client.post('/api/auth/register/', {
            'username': 'DEMO_STUDENT', 'email': 'x@example.com', 'password': '123',
        })
        self.assertEqual(response.status_code, 400)
        self.assertIn('username', response.data)

    def test_me_shows_role(self):
        self.login('demo_instructor')
        self.assertEqual(self.client.get('/api/me/').data['role'], 'instructor')

    def test_me_needs_login(self):
        self.assertEqual(self.client.get('/api/me/').status_code, 401)

    # ---------- Public ----------

    def test_catalog_shows_only_published_courses(self):
        Course.objects.filter(pk=self.course.pk).update(is_published=False)
        titles = [c['title'] for c in self.client.get('/api/courses/').data]
        self.assertNotIn('Python Basics', titles)
        self.assertIn('Web Development Basics', titles)
        self.assertEqual(self.client.get(f'/api/courses/{self.course.pk}/').status_code, 404)

    def test_catalog_search_and_category_filter(self):
        data = self.client.get('/api/courses/?search=python').data
        self.assertEqual([c['title'] for c in data], ['Python Basics'])
        category_id = self.course.category_id
        data = self.client.get(f'/api/courses/?category={category_id}').data
        self.assertEqual([c['title'] for c in data], ['Python Basics'])

    def test_course_detail_has_numbered_titles_but_no_content(self):
        data = self.client.get(f'/api/courses/{self.course.pk}/').data
        first_unit = data['units'][0]
        self.assertEqual(first_unit['lessons'][0]['number'], '1.1')
        self.assertEqual(data['units'][1]['lessons'][0]['number'], '2.1')
        self.assertNotIn('content', first_unit['lessons'][0])
        self.assertIsNone(data['is_enrolled'])
        self.assertEqual(data['lesson_count'], 5)

    def test_lessons_of_a_deleted_unit_show_as_other_lessons(self):
        Unit.objects.filter(course=self.course, order=1).delete()
        data = self.client.get(f'/api/courses/{self.course.pk}/').data
        self.assertEqual(data['units'][-1]['title'], 'Other lessons')
        self.assertEqual(len(data['units'][-1]['lessons']), 2)

    # ---------- Students ----------

    def test_enroll_then_learn(self):
        self.login('demo_student')
        self.assertEqual(self.client.get(f'/api/courses/{self.course.pk}/learn/').status_code, 403)
        self.assertEqual(self.client.post(f'/api/courses/{self.course.pk}/enroll/').status_code, 201)
        self.assertEqual(self.client.post(f'/api/courses/{self.course.pk}/enroll/').status_code, 200)
        data = self.client.get(f'/api/courses/{self.course.pk}/learn/').data
        self.assertIn('content', data['units'][0]['lessons'][0])
        self.assertTrue(self.client.get(f'/api/courses/{self.course.pk}/').data['is_enrolled'])

    def test_instructor_cannot_enroll(self):
        self.login('demo_instructor')
        self.assertEqual(self.client.post(f'/api/courses/{self.course.pk}/enroll/').status_code, 403)

    def test_complete_and_undo_updates_progress(self):
        self.enroll()
        self.login('demo_student')
        url = f'/api/courses/{self.course.pk}/lessons/{self.lesson.pk}/complete/'
        self.client.post(url)
        my_course = self.client.get('/api/my-courses/').data[0]
        self.assertEqual((my_course['completed_count'], my_course['progress']), (1, 20))
        self.client.delete(url)
        self.assertFalse(LessonProgress.objects.exists())

    def test_quiz_never_sends_correct_answers(self):
        self.enroll()
        self.login('demo_student')
        data = self.client.get(f'/api/courses/{self.course.pk}/lessons/{self.lesson.pk}/quiz/').data
        self.assertNotIn('is_correct', str(data))
        self.assertEqual(len(data['questions']), 2)

    def test_quiz_submit_scores_and_saves_attempt(self):
        self.enroll()
        self.login('demo_student')
        questions = self.lesson.quiz.questions.all()
        right = Choice.objects.get(question=questions[0], is_correct=True)
        wrong = Choice.objects.filter(question=questions[1], is_correct=False).first()
        response = self.client.post(
            f'/api/courses/{self.course.pk}/lessons/{self.lesson.pk}/quiz/submit/',
            {'answers': {str(questions[0].id): right.id, str(questions[1].id): wrong.id}},
            format='json',
        )
        self.assertEqual(response.data, {'score': 1, 'total': 2})
        attempts = self.client.get('/api/my-attempts/').data
        self.assertEqual(attempts[0]['course_title'], 'Python Basics')

    def test_correct_choice_from_another_question_does_not_count(self):
        self.enroll()
        self.login('demo_student')
        questions = self.lesson.quiz.questions.all()
        other_right = Choice.objects.get(question=questions[1], is_correct=True)
        response = self.client.post(
            f'/api/courses/{self.course.pk}/lessons/{self.lesson.pk}/quiz/submit/',
            {'answers': {str(questions[0].id): other_right.id}},
            format='json',
        )
        self.assertEqual(response.data['score'], 0)

    def test_quiz_needs_enrollment(self):
        self.login('demo_student')
        url = f'/api/courses/{self.course.pk}/lessons/{self.lesson.pk}/quiz/'
        self.assertEqual(self.client.get(url).status_code, 403)
