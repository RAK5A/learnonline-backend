import random

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.management import call_command
from django.core.management.base import BaseCommand
from django.db import transaction

from courses.demo_courses import COURSES
from courses.models import Category, Choice, Course, Lesson, Question, Quiz, Unit

User = get_user_model()

# Demo accounts only, for local testing and the presentation.
DEMO_PASSWORD = 'demo12345'

CATEGORIES = ['Programming', 'Web Development', 'Data Science', 'Design']


def make_user(username, first_name, last_name, group_name, is_staff):
    """Create a demo user once; on later runs, leave the existing one alone."""
    user, created = User.objects.get_or_create(
        username=username,
        defaults={
            'email': f'{username}@example.com',
            'first_name': first_name,
            'last_name': last_name,
            'is_staff': is_staff,  # instructors need this to log in to the Django admin
        },
    )
    if created:
        user.set_password(DEMO_PASSWORD)
        user.save()
    user.groups.add(Group.objects.get(name=group_name))
    return user


class Command(BaseCommand):
    help = 'Create demo accounts, categories and sample courses (safe to run again)'

    @transaction.atomic  # all or nothing: a crash halfway leaves no half-built course
    def handle(self, *args, **options):
        call_command('setup_roles', stdout=self.stdout)

        instructor = make_user('demo_instructor', 'Demo', 'Instructor', 'Instructor', is_staff=True)
        make_user('demo_student', 'Demo', 'Student', 'Student', is_staff=False)

        categories = {name: Category.objects.get_or_create(name=name)[0] for name in CATEGORIES}

        for data in COURSES:
            if Course.objects.filter(title=data['title']).exists():
                self.stdout.write(f'Skipped "{data["title"]}" (already exists).')
                continue

            course = Course.objects.create(
                title=data['title'],
                description=data['description'],
                category=categories[data['category']],
                instructor=instructor,
                status=Course.Status.PUBLISHED,
            )
            for unit_order, unit_data in enumerate(data['units'], start=1):
                unit = Unit.objects.create(course=course, title=unit_data['title'], order=unit_order)
                for lesson_order, lesson_data in enumerate(unit_data['lessons'], start=1):
                    lesson = Lesson.objects.create(
                        course=course,
                        unit=unit,
                        title=lesson_data['title'],
                        content=lesson_data['content'],
                        order=lesson_order,
                    )
                    quiz_title, questions = lesson_data['quiz']
                    quiz = Quiz.objects.create(lesson=lesson, title=quiz_title)
                    for question_text, choices in questions:
                        question = Question.objects.create(quiz=quiz, text=question_text)
                        # Mix the choices, so the correct one is not always first. Using the
                        # question text as the seed gives the same order on every computer.
                        mixed = random.Random(question_text).sample(choices, len(choices))
                        for choice_text, is_correct in mixed:
                            Choice.objects.create(question=question, text=choice_text, is_correct=is_correct)

            self.stdout.write(self.style.SUCCESS(f'Created "{course.title}".'))

        self.stdout.write(self.style.SUCCESS(
            f'Done. Demo logins: demo_instructor / demo_student, password "{DEMO_PASSWORD}".'
        ))
