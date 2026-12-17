import shutil
import tempfile
from io import BytesIO, StringIO
from pathlib import Path

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import call_command
from django.test import override_settings
from PIL import Image
from rest_framework.test import APITestCase

from .models import Choice, Course, Enrollment, Lesson, LessonProgress, Unit

TEST_MEDIA = tempfile.mkdtemp()  # test uploads go here, never into the real media/ folder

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


class InstructorApiTests(APITestCase):
    """The instructor endpoints: each instructor reaches only their own courses."""

    @classmethod
    def setUpTestData(cls):
        call_command('seed_demo', stdout=StringIO())
        cls.course = Course.objects.get(title='Python Basics')
        cls.lesson = Lesson.objects.filter(course=cls.course).order_by('unit__order', 'order').first()
        cls.other = User.objects.create_user('other_instructor', password='demo12345')
        cls.other.groups.add(Group.objects.get(name='Instructor'))

    def login(self, username):
        response = self.client.post('/api/auth/login/', {'username': username, 'password': 'demo12345'})
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {response.data['access']}")

    def url(self, rest=''):
        return f'/api/instructor/courses/{self.course.pk}/{rest}'

    def test_students_are_kept_out(self):
        self.login('demo_student')
        self.assertEqual(self.client.get('/api/instructor/courses/').status_code, 403)

    def test_instructor_sees_only_own_courses(self):
        self.login('other_instructor')
        self.assertEqual(self.client.get('/api/instructor/courses/').data, [])
        self.assertEqual(self.client.get(self.url()).status_code, 404)
        self.assertEqual(self.client.get(self.url('students/')).status_code, 404)

    def test_create_course_starts_as_draft_owned_by_creator(self):
        self.login('other_instructor')
        response = self.client.post('/api/instructor/courses/', {
            'title': 'Khmer Typing', 'description': 'Type fast.', 'category': self.course.category_id,
        })
        self.assertEqual(response.status_code, 201)
        self.assertFalse(response.data['is_published'])
        self.assertEqual(response.data['instructor_name'], 'other_instructor')

    def test_publish_switch_and_no_delete(self):
        self.login('demo_instructor')
        response = self.client.patch(self.url(), {'is_published': False})
        self.assertFalse(response.data['is_published'])
        self.assertEqual(self.client.delete(self.url()).status_code, 405)

    def test_new_unit_and_lesson_go_at_the_end(self):
        self.login('demo_instructor')
        unit = self.client.post(self.url('units/'), {'title': 'Files'}).data
        self.assertEqual(unit['order'], 3)
        lesson = self.client.post(self.url('lessons/'), {'title': 'Reading files', 'unit': unit['id']}).data
        self.assertEqual(lesson['order'], 1)

    def test_lesson_cannot_use_another_courses_unit(self):
        self.login('demo_instructor')
        foreign_unit = Unit.objects.exclude(course=self.course).first()
        response = self.client.post(self.url('lessons/'), {'title': 'X', 'unit': foreign_unit.pk})
        self.assertEqual(response.status_code, 400)

    def test_quiz_builder_save_read_and_validate(self):
        self.login('demo_instructor')
        quiz_url = self.url(f'lessons/{self.lesson.pk}/quiz/')
        quiz = {'title': 'New quiz', 'questions': [{'text': '2 + 2?', 'choices': [
            {'text': '4', 'is_correct': True}, {'text': '5', 'is_correct': False},
        ]}]}
        self.assertEqual(self.client.put(quiz_url, quiz, format='json').status_code, 200)
        data = self.client.get(quiz_url).data
        self.assertEqual(len(data['questions']), 1)
        self.assertTrue(data['questions'][0]['choices'][0]['is_correct'])

        quiz['questions'][0]['choices'][1]['is_correct'] = True  # two correct answers
        self.assertEqual(self.client.put(quiz_url, quiz, format='json').status_code, 400)

        self.assertEqual(self.client.delete(quiz_url).status_code, 204)
        self.assertEqual(self.client.get(quiz_url).status_code, 404)

    def test_students_list_shows_progress_and_best_score(self):
        student = User.objects.get(username='demo_student')
        Enrollment.objects.create(student=student, course=self.course)
        LessonProgress.objects.create(student=student, lesson=self.lesson)
        self.lesson.quiz.attempts.create(student=student, score=1, total=2)
        self.lesson.quiz.attempts.create(student=student, score=2, total=2)

        self.login('demo_instructor')
        row = self.client.get(self.url('students/')).data['students'][0]
        self.assertEqual((row['completed_count'], row['progress']), (1, 20))
        self.assertEqual((row['quizzes'][0]['best_score'], row['quizzes'][0]['attempts']), (2, 2))


def picture(name='cpu.png'):
    """A tiny real PNG file, as if picked in a file chooser."""
    buffer = BytesIO()
    Image.new('RGB', (4, 4), 'blue').save(buffer, 'PNG')
    return SimpleUploadedFile(name, buffer.getvalue(), content_type='image/png')


@override_settings(MEDIA_ROOT=TEST_MEDIA)
class ImageTests(APITestCase):
    """Course covers, lesson pictures and question pictures."""

    @classmethod
    def setUpTestData(cls):
        call_command('seed_demo', stdout=StringIO())
        cls.course = Course.objects.get(title='Python Basics')
        cls.lesson = Lesson.objects.filter(course=cls.course).order_by('unit__order', 'order').first()
        cls.other = User.objects.create_user('other_instructor', password='demo12345')
        cls.other.groups.add(Group.objects.get(name='Instructor'))

    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(TEST_MEDIA, ignore_errors=True)

    def login(self, username):
        response = self.client.post('/api/auth/login/', {'username': username, 'password': 'demo12345'})
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {response.data['access']}")

    def url(self, rest=''):
        return f'/api/instructor/courses/{self.course.pk}/{rest}'

    def test_cover_upload_shows_in_catalog_and_can_be_removed(self):
        self.login('demo_instructor')
        response = self.client.patch(self.url(), {'cover_image': picture()}, format='multipart')
        self.assertEqual(response.status_code, 200)
        cover = response.data['cover_image']
        self.assertTrue(cover.startswith('/media/covers/'))
        self.assertEqual(self.client.get(f'/api/courses/{self.course.pk}/').data['cover_image'], cover)

        response = self.client.patch(self.url(), {'cover_image': None}, format='json')
        self.assertIsNone(response.data['cover_image'])
        self.assertFalse((Path(TEST_MEDIA) / cover.removeprefix('/media/')).exists())

    def test_upload_rejects_files_that_are_not_pictures(self):
        self.login('demo_instructor')
        fake = SimpleUploadedFile('virus.png', b'not really a picture', content_type='image/png')
        response = self.client.patch(self.url(), {'cover_image': fake}, format='multipart')
        self.assertEqual(response.status_code, 400)
        response = self.client.patch(self.url(), {'cover_image': picture('cpu.gif')}, format='multipart')
        self.assertEqual(response.status_code, 400)

    def test_lesson_picture_gives_markdown_snippet(self):
        self.login('demo_instructor')
        images_url = self.url(f'lessons/{self.lesson.pk}/images/')
        response = self.client.post(images_url, {'image': picture(), 'caption': 'A CPU'}, format='multipart')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data['markdown'], f"![A CPU]({response.data['image']})")

        self.login('other_instructor')  # not their course
        self.assertEqual(self.client.get(images_url).status_code, 404)

        self.login('demo_instructor')
        self.assertEqual(self.client.delete(f"{images_url}{response.data['id']}/").status_code, 204)
        self.assertEqual(self.client.get(images_url).data, [])

    def test_question_picture_shows_to_students_and_survives_quiz_save(self):
        self.login('demo_instructor')
        quiz_url = self.url(f'lessons/{self.lesson.pk}/quiz/')
        first = self.client.get(quiz_url).data['questions'][0]
        response = self.client.put(
            f"{quiz_url}questions/{first['id']}/image/", {'image': picture()}, format='multipart'
        )
        self.assertEqual(response.status_code, 200)
        image = response.data['image']

        # Save the quiz again: the question sent with its id keeps its picture
        quiz = self.client.get(quiz_url).data
        saved = self.client.put(quiz_url, quiz, format='json').data
        self.assertEqual(saved['questions'][0]['image'], image)

        student = User.objects.get(username='demo_student')
        Enrollment.objects.create(student=student, course=self.course)
        self.login('demo_student')
        data = self.client.get(f'/api/courses/{self.course.pk}/lessons/{self.lesson.pk}/quiz/').data
        self.assertEqual(data['questions'][0]['image'], image)
        self.assertIsNone(data['questions'][1]['image'])
