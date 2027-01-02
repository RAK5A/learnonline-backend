import shutil
import tempfile
from io import BytesIO, StringIO
from pathlib import Path

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.cache import cache
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import call_command
from django.test import override_settings
from PIL import Image
from rest_framework.test import APITestCase as DRFTestCase

from .models import AdminAction, Category, Choice, Course, Enrollment, Lesson, LessonProgress, Unit

TEST_MEDIA = tempfile.mkdtemp()  # test uploads go here, never into the real media/ folder

User = get_user_model()


class APITestCase(DRFTestCase):
    """
    DRF's test case, plus: every test starts with a fresh login attempt counter.
    Without this, the tests' many logins would trip the attempt limit.
    """

    def setUp(self):
        cache.clear()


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

    def test_register_rejects_usernames_with_spaces_or_symbols(self):
        for username in ('so kha', '<b>sokha</b>', 'sokha&co'):
            response = self.client.post('/api/auth/register/', {
                'username': username, 'email': 'x@example.com', 'password': 'a-Strong-pass-123',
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
        Course.objects.filter(pk=self.course.pk).update(status=Course.Status.DRAFT)
        titles = [c['title'] for c in self.client.get('/api/courses/').data]
        self.assertNotIn('Python Basics', titles)
        self.assertIn('Web Development Basics', titles)
        self.assertEqual(self.client.get(f'/api/courses/{self.course.pk}/').status_code, 404)

    def test_catalog_search_and_category_filter(self):
        data = self.client.get('/api/courses/?search=python').data
        self.assertEqual([c['title'] for c in data], ['Python Basics'])
        category_id = self.course.category_id
        data = self.client.get(f'/api/courses/?category={category_id}').data
        self.assertCountEqual([c['title'] for c in data], ['Python Basics', 'Git and GitHub Basics'])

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

    def test_quiz_changed_while_taking_it_is_not_scored(self):
        self.enroll()
        self.login('demo_student')
        question = self.lesson.quiz.questions.first()
        answers = {str(question.id): question.choices.get(is_correct=True).id}
        question.delete()  # what the quiz builder does when the instructor saves
        response = self.client.post(
            f'/api/courses/{self.course.pk}/lessons/{self.lesson.pk}/quiz/submit/', {'answers': answers}, format='json',
        )
        self.assertEqual(response.status_code, 409)
        self.assertTrue(response.data['quiz_changed'])
        self.assertEqual(self.student.attempts.count(), 0)

    def test_login_saves_last_login(self):
        self.assertIsNone(self.student.last_login)
        self.login('demo_student')
        self.student.refresh_from_db()
        self.assertIsNotNone(self.student.last_login)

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
        self.assertEqual(response.data['status'], 'draft')
        self.assertEqual(response.data['instructor_name'], 'other_instructor')

    def test_instructor_cannot_publish_or_delete_by_editing(self):
        self.login('demo_instructor')
        self.client.patch(self.url(), {'status': 'draft', 'is_featured': True})
        self.course.refresh_from_db()
        self.assertEqual((self.course.status, self.course.is_featured), ('published', False))  # ignored
        self.assertEqual(self.client.delete(self.url()).status_code, 405)

    def test_review_flow_submit_withdraw_unpublish(self):
        self.login('demo_instructor')
        status_url = self.url('status/')
        response = self.client.post(status_url, {'action': 'unpublish'})
        self.assertEqual(response.data['status'], 'draft')
        self.assertEqual(self.client.get(f'/api/courses/{self.course.pk}/').status_code, 404)  # hidden

        self.assertEqual(self.client.post(status_url, {'action': 'submit'}).data['status'], 'pending')
        self.assertEqual(self.client.post(status_url, {'action': 'submit'}).status_code, 400)  # already pending
        self.assertEqual(self.client.post(status_url, {'action': 'withdraw'}).data['status'], 'draft')

    def test_cannot_submit_a_course_without_lessons(self):
        self.login('other_instructor')
        course = self.client.post('/api/instructor/courses/', {'title': 'Empty', 'category': self.course.category_id}).data
        response = self.client.post(f"/api/instructor/courses/{course['id']}/status/", {'action': 'submit'})
        self.assertEqual(response.status_code, 400)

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

        # The quiz grows to 5 questions: 3/5 is a worse result than the old 2/2
        self.lesson.quiz.attempts.create(student=student, score=3, total=5)
        best = self.client.get(self.url('students/')).data['students'][0]['quizzes'][0]
        self.assertEqual((best['best_score'], best['total'], best['attempts']), (2, 2, 3))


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


class AdminPanelTests(APITestCase):
    """The admin panel API and its safety rules."""

    @classmethod
    def setUpTestData(cls):
        call_command('seed_demo', stdout=StringIO())
        cls.boss = User.objects.create_superuser('boss', 'boss@example.com', 'demo12345')
        cls.student = User.objects.get(username='demo_student')
        cls.instructor = User.objects.get(username='demo_instructor')
        cls.course = Course.objects.get(title='Python Basics')

    def login(self, username):
        response = self.client.post('/api/auth/login/', {'username': username, 'password': 'demo12345'})
        self.assertEqual(response.status_code, 200)
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {response.data['access']}")

    def test_only_the_admin_gets_in(self):
        self.login('demo_instructor')
        self.assertEqual(self.client.get('/api/admin/stats/').status_code, 403)
        self.login('boss')
        totals = self.client.get('/api/admin/stats/').data['totals']
        published = Course.objects.filter(status=Course.Status.PUBLISHED).count()
        self.assertEqual((totals['students'], totals['published']), (1, published))

    def test_approve_and_reject_a_pending_course(self):
        Course.objects.filter(pk=self.course.pk).update(status=Course.Status.PENDING)
        self.login('boss')
        review = f'/api/admin/courses/{self.course.pk}/review/'
        self.assertEqual(len(self.client.get('/api/admin/courses/?status=pending').data), 1)

        self.assertEqual(self.client.post(review, {'decision': 'reject'}).status_code, 400)  # needs a note
        response = self.client.post(review, {'decision': 'reject', 'note': 'Lesson 2.1 is empty'})
        self.assertEqual((response.data['status'], response.data['review_note']), ('draft', 'Lesson 2.1 is empty'))

        Course.objects.filter(pk=self.course.pk).update(status=Course.Status.PENDING)
        response = self.client.post(review, {'decision': 'approve'})
        self.assertEqual((response.data['status'], response.data['review_note']), ('published', ''))
        self.assertEqual(AdminAction.objects.first().action, 'approved course')

    def test_a_course_without_lessons_cannot_be_published(self):
        self.login('boss')
        empty = Course.objects.create(title='Empty', category=self.course.category, instructor=self.instructor)
        response = self.client.patch(f'/api/admin/courses/{empty.pk}/', {'status': 'published'})
        self.assertEqual(response.status_code, 400)

        Course.objects.filter(pk=empty.pk).update(status=Course.Status.PENDING)
        response = self.client.post(f'/api/admin/courses/{empty.pk}/review/', {'decision': 'approve'})
        self.assertEqual(response.status_code, 400)
        empty.refresh_from_db()
        self.assertEqual(empty.status, 'pending')

    def test_publishing_from_the_course_editor_is_logged_for_the_admin_only(self):
        status_url = f'/api/instructor/courses/{self.course.pk}/status/'
        self.login('demo_instructor')
        self.assertEqual(self.client.post(status_url, {'action': 'unpublish'}).status_code, 200)
        self.assertEqual(AdminAction.objects.count(), 0)

        self.login('boss')
        self.client.post(status_url, {'action': 'submit'})
        self.client.post(status_url, {'action': 'unpublish'})
        actions = list(AdminAction.objects.order_by('id').values_list('action', 'target'))
        self.assertEqual(actions, [('published course', 'Python Basics'), ('unpublished course', 'Python Basics')])

    def test_user_details_show_the_best_attempt(self):
        Enrollment.objects.create(student=self.student, course=self.course)
        quiz = self.course.lessons.first().quiz
        quiz.attempts.create(student=self.student, score=2, total=2)
        quiz.attempts.create(student=self.student, score=3, total=5)
        self.login('boss')
        best = self.client.get(f'/api/admin/users/{self.student.pk}/').data['enrollments'][0]['quizzes'][0]
        self.assertEqual((best['best_score'], best['total'], best['attempts']), (2, 2, 2))

    def test_feature_a_course_shows_on_home_page(self):
        self.login('boss')
        self.client.patch(f'/api/admin/courses/{self.course.pk}/', {'is_featured': True})
        featured = self.client.get('/api/courses/?featured=true').data
        self.assertEqual([c['title'] for c in featured], ['Python Basics'])
        # Unpublishing also removes it from the featured list
        self.client.patch(f'/api/admin/courses/{self.course.pk}/', {'status': 'draft'})
        self.course.refresh_from_db()
        self.assertFalse(self.course.is_featured)

    def test_admin_cannot_change_self_or_other_admins(self):
        self.login('boss')
        response = self.client.patch(f'/api/admin/users/{self.boss.pk}/', {'is_active': False})
        self.assertEqual(response.status_code, 400)
        other_admin = User.objects.create_superuser('boss2', 'b2@example.com', 'demo12345')
        response = self.client.patch(f'/api/admin/users/{other_admin.pk}/', {'role': 'student'})
        self.assertEqual(response.status_code, 400)

    def test_instructor_with_courses_cannot_be_demoted(self):
        self.login('boss')
        response = self.client.patch(f'/api/admin/users/{self.instructor.pk}/', {'role': 'student'})
        self.assertEqual(response.status_code, 400)
        self.assertIn('Give them to another instructor', response.data['detail'])

    def test_upgrading_an_enrolled_student_needs_confirmation(self):
        Enrollment.objects.create(student=self.student, course=self.course)
        self.login('boss')
        url = f'/api/admin/users/{self.student.pk}/'
        self.assertEqual(self.client.patch(url, {'role': 'instructor'}).status_code, 409)
        response = self.client.patch(url, {'role': 'instructor', 'confirm': True}, format='json')
        self.assertEqual(response.data['role'], 'instructor')
        self.assertEqual(len(response.data['enrollments']), 1)  # records are kept

    def test_deactivated_user_cannot_log_in(self):
        self.login('boss')
        self.client.patch(f'/api/admin/users/{self.student.pk}/', {'is_active': False})
        self.client.credentials()
        response = self.client.post('/api/auth/login/', {'username': 'demo_student', 'password': 'demo12345'})
        self.assertEqual(response.status_code, 401)
        self.assertEqual(AdminAction.objects.first().action, 'deactivated account')

    def test_create_instructor_and_filter_users(self):
        self.login('boss')
        response = self.client.post('/api/admin/users/', {
            'username': 'sokha', 'email': 'sokha@example.com', 'password': 'a-Strong-pass-123',
        })
        self.assertEqual((response.status_code, response.data['role']), (201, 'instructor'))
        names = [u['username'] for u in self.client.get('/api/admin/users/?role=instructor').data['results']]
        self.assertEqual(sorted(names), ['demo_instructor', 'sokha'])

    def test_remove_student_from_course_keeps_progress(self):
        enrollment = Enrollment.objects.create(student=self.student, course=self.course)
        LessonProgress.objects.create(student=self.student, lesson=self.course.lessons.first())
        self.login('boss')
        self.assertEqual(self.client.delete(f'/api/admin/enrollments/{enrollment.pk}/').status_code, 204)
        self.assertFalse(Enrollment.objects.filter(pk=enrollment.pk).exists())
        self.assertTrue(LessonProgress.objects.filter(student=self.student).exists())

    def test_categories_used_by_courses_cannot_be_deleted(self):
        self.login('boss')
        used = self.course.category
        response = self.client.delete(f'/api/admin/categories/{used.pk}/')
        self.assertEqual(response.status_code, 400)
        self.assertEqual(self.client.post('/api/admin/categories/', {'name': 'programming'}).status_code, 400)  # duplicate
        new = self.client.post('/api/admin/categories/', {'name': 'Hardware'}).data
        self.assertEqual(self.client.delete(f"/api/admin/categories/{new['id']}/").status_code, 204)
        self.assertFalse(Category.objects.filter(name='Hardware').exists())

    def test_login_attempt_limit(self):
        for _ in range(10):
            self.client.post('/api/auth/login/', {'username': 'demo_student', 'password': 'wrong'})
        response = self.client.post('/api/auth/login/', {'username': 'demo_student', 'password': 'demo12345'})
        self.assertEqual(response.status_code, 429)  # even the right password waits a minute
