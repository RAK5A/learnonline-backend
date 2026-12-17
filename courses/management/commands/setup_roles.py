from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand

# What an Instructor may do in the Django admin (their own courses only;
# InstructorScopedAdmin hides everyone else's rows). Courses can't be deleted.
INSTRUCTOR_PERMISSIONS = {
    'category': ['view'],
    'course': ['add', 'change', 'view'],
    'unit': ['add', 'change', 'delete', 'view'],
    'lesson': ['add', 'change', 'delete', 'view'],
    'lessonimage': ['add', 'change', 'delete', 'view'],
    'quiz': ['add', 'change', 'delete', 'view'],
    'question': ['add', 'change', 'delete', 'view'],
    'choice': ['add', 'change', 'delete', 'view'],
    'enrollment': ['view'],
    'lessonprogress': ['view'],
    'attempt': ['view'],
}


class Command(BaseCommand):
    help = 'Create the Student and Instructor groups with their permissions (safe to run again)'

    def handle(self, *args, **options):
        Group.objects.get_or_create(name='Student')
        instructor, _ = Group.objects.get_or_create(name='Instructor')

        codenames = [
            f'{action}_{model}'
            for model, actions in INSTRUCTOR_PERMISSIONS.items()
            for action in actions
        ]
        permissions = Permission.objects.filter(
            content_type__app_label='courses', codename__in=codenames
        )
        instructor.permissions.set(permissions)

        self.stdout.write(self.style.SUCCESS(
            f'Groups ready: Student, and Instructor with {permissions.count()} permissions.'
        ))
