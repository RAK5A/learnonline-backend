from rest_framework.permissions import BasePermission


def get_role(user):
    """'admin', 'instructor' or 'student'. The frontend uses this to pick menus and pages."""
    if user.is_superuser:
        return 'admin'
    if user.groups.filter(name='Instructor').exists():
        return 'instructor'
    return 'student'


class IsStudent(BasePermission):
    """Only logged-in users in the Student group."""

    message = 'Only students can do this.'

    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.groups.filter(name='Student').exists()


class IsAdmin(BasePermission):
    """Only the Admin (superuser): the admin panel endpoints."""

    message = 'Only the Admin can do this.'

    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.is_superuser


class IsInstructor(BasePermission):
    """Instructors and the Admin (superuser)."""

    message = 'Only instructors can do this.'

    def has_permission(self, request, view):
        user = request.user
        return user.is_authenticated and (
            user.is_superuser or user.groups.filter(name='Instructor').exists()
        )
