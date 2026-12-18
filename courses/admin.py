from django.contrib import admin
from django.contrib.auth import get_user_model
from django.db.models import Q
from django.utils.html import format_html

from .models import (
    AdminAction, Attempt, Category, Choice, Course, Enrollment, Lesson, LessonImage,
    LessonProgress, Question, Quiz, Unit,
)

User = get_user_model()


class InstructorScopedAdmin(admin.ModelAdmin):
    """Superusers see everything. Instructors only see rows that belong to their own courses."""

    # Path from this model to the instructor who owns it, e.g. 'course__instructor'
    owner_lookup = None
    # Dropdown field name -> path from the related model to its instructor
    scoped_foreign_keys = {}

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        if not self.owner_lookup:
            return qs.none()
        return qs.filter(**{self.owner_lookup: request.user})

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        lookup = self.scoped_foreign_keys.get(db_field.name)
        if lookup and not request.user.is_superuser:
            related_model = db_field.remote_field.model
            kwargs['queryset'] = related_model.objects.filter(**{lookup: request.user})
        return super().formfield_for_foreignkey(db_field, request, **kwargs)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


class UnitInline(admin.TabularInline):
    model = Unit
    extra = 1


class LessonInline(admin.StackedInline):
    model = Lesson
    extra = 1

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        # Only offer the units of the course being edited
        if db_field.name == 'unit':
            course_id = request.resolver_match.kwargs.get('object_id')
            kwargs['queryset'] = Unit.objects.filter(course_id=course_id)
        return super().formfield_for_foreignkey(db_field, request, **kwargs)


class EnrollmentInline(admin.TabularInline):
    model = Enrollment
    extra = 0
    can_delete = False
    fields = ('student', 'enrolled_at')
    readonly_fields = ('student', 'enrolled_at')
    verbose_name_plural = 'Enrolled students'

    def has_add_permission(self, request, obj=None):
        return False


@admin.register(Course)
class CourseAdmin(InstructorScopedAdmin):
    owner_lookup = 'instructor'
    list_display = ('title', 'category', 'instructor', 'status', 'is_featured', 'created_at')
    list_filter = ('status', 'is_featured', 'category')
    search_fields = ('title',)
    inlines = [UnitInline, LessonInline, EnrollmentInline]

    def get_readonly_fields(self, request, obj=None):
        if request.user.is_superuser:
            return ('submitted_at',)
        # Instructors can't publish or feature their own course here either:
        # publishing goes through the Admin's review.
        return ('instructor', 'status', 'review_note', 'submitted_at', 'is_featured')

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        # The superuser must pick an instructor, so no course ends up ownerless
        if db_field.name == 'instructor':
            kwargs['queryset'] = User.objects.filter(
                Q(groups__name='Instructor') | Q(is_superuser=True)
            ).distinct()
            kwargs['required'] = True
        return super().formfield_for_foreignkey(db_field, request, **kwargs)

    def save_model(self, request, obj, form, change):
        if not change and not request.user.is_superuser:
            obj.instructor = request.user
        super().save_model(request, obj, form, change)

    def has_delete_permission(self, request, obj=None):
        # Courses are never deleted (it would wipe students' records). Unpublish instead.
        return False


@admin.register(Unit)
class UnitAdmin(InstructorScopedAdmin):
    owner_lookup = 'course__instructor'
    scoped_foreign_keys = {'course': 'instructor'}
    list_display = ('title', 'course', 'order')
    list_filter = ('course',)


class LessonImageInline(admin.TabularInline):
    """Upload pictures here, save, then copy the Markdown snippet into the lesson content."""

    model = LessonImage
    extra = 1
    fields = ('image', 'caption', 'preview', 'markdown')
    readonly_fields = ('preview', 'markdown')

    @admin.display(description='Preview')
    def preview(self, obj):
        if not obj.image:
            return '-'
        return format_html('<img src="{}" style="max-height:80px;border-radius:6px">', obj.image.url)

    @admin.display(description='Paste this into the content')
    def markdown(self, obj):
        return format_html('<code>{}</code>', obj.markdown) if obj.image else 'Save first'


@admin.register(Lesson)
class LessonAdmin(InstructorScopedAdmin):
    owner_lookup = 'course__instructor'
    scoped_foreign_keys = {'course': 'instructor', 'unit': 'course__instructor'}
    list_display = ('title', 'course', 'unit', 'order')
    list_filter = ('course',)
    inlines = [LessonImageInline]


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1
    show_change_link = True  # link to the question page, where choices are edited


@admin.register(Quiz)
class QuizAdmin(InstructorScopedAdmin):
    owner_lookup = 'lesson__course__instructor'
    scoped_foreign_keys = {'lesson': 'course__instructor'}
    list_display = ('title', 'lesson')
    inlines = [QuestionInline]


class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 3


@admin.register(Question)
class QuestionAdmin(InstructorScopedAdmin):
    owner_lookup = 'quiz__lesson__course__instructor'
    scoped_foreign_keys = {'quiz': 'lesson__course__instructor'}
    list_display = ('text', 'quiz')
    inlines = [ChoiceInline]


@admin.register(Enrollment)
class EnrollmentAdmin(InstructorScopedAdmin):
    owner_lookup = 'course__instructor'
    list_display = ('student', 'course', 'enrolled_at')
    list_filter = ('course',)


@admin.register(LessonProgress)
class LessonProgressAdmin(InstructorScopedAdmin):
    owner_lookup = 'lesson__course__instructor'
    list_display = ('student', 'lesson', 'completed_at')


@admin.register(Attempt)
class AttemptAdmin(InstructorScopedAdmin):
    owner_lookup = 'quiz__lesson__course__instructor'
    list_display = ('student', 'quiz', 'score', 'total', 'taken_at')


@admin.register(AdminAction)
class AdminActionAdmin(admin.ModelAdmin):
    """The activity log is read-only: entries are only written by the admin panel."""

    list_display = ('created_at', 'actor', 'action', 'target')
    search_fields = ('target', 'action')

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
