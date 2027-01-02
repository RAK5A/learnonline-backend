from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers

from .models import (
    IMAGE_VALIDATORS, AdminAction, Attempt, Category, Choice, Course, Lesson, LessonImage, Question, Quiz, Unit,
)
from .permissions import get_role

User = get_user_model()


def display_name(user):
    """'First Last' if the user gave a name, otherwise their username."""
    if user is None:
        return None
    return user.get_full_name() or user.username


class ImageUrlField(serializers.ImageField):
    """
    Accepts an uploaded picture (JPG, PNG or WebP, at most MAX_IMAGE_MB) and always sends
    back a short address like /media/covers/cpu.jpg, or null when there's none.
    The frontend puts the server address in front (mediaUrl() in api.js), the same
    way it does for pictures pasted into lesson Markdown.
    """

    def __init__(self, **kwargs):
        kwargs.setdefault('validators', list(IMAGE_VALIDATORS))
        super().__init__(**kwargs)

    def to_representation(self, value):
        return value.url if value else None


# ---------- Accounts ----------

class RegisterSerializer(serializers.Serializer):
    # Django's own rule: letters, numbers and @ . + - _ only (no spaces or symbols like <b>)
    username = serializers.CharField(max_length=150, validators=[User.username_validator])
    email = serializers.EmailField(max_length=254)
    password = serializers.CharField(write_only=True)
    first_name = serializers.CharField(max_length=150, required=False, allow_blank=True)
    last_name = serializers.CharField(max_length=150, required=False, allow_blank=True)

    def validate_username(self, value):
        if User.objects.filter(username__iexact=value).exists():
            raise serializers.ValidationError('This username is already taken.')
        return value

    def validate_email(self, value):
        value = value.lower()
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError('An account with this email already exists.')
        return value

    def validate(self, data):
        # Django's password rules: long enough, not too common, not all numbers,
        # not too similar to the username.
        user = User(username=data.get('username'), email=data.get('email'))
        try:
            validate_password(data['password'], user)
        except DjangoValidationError as error:
            raise serializers.ValidationError({'password': list(error.messages)})
        return data

    group_name = 'Student'  # every account made by registering is a Student

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        user.groups.add(Group.objects.get_or_create(name=self.group_name)[0])
        return user


class CreateInstructorSerializer(RegisterSerializer):
    """The admin panel's "create instructor account" form: same checks as registering."""

    group_name = 'Instructor'

    def create(self, validated_data):
        user = super().create(validated_data)
        user.is_staff = True  # lets them use the Django admin as a fallback
        user.save(update_fields=['is_staff'])
        return user


class MeSerializer(serializers.ModelSerializer):
    role = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'role']

    def get_role(self, user):
        return get_role(user)


# ---------- Public catalog ----------

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']


class CourseListSerializer(serializers.ModelSerializer):
    """One course card in the catalog. lesson_count comes from the view's annotate()."""

    category = CategorySerializer(read_only=True)
    instructor_name = serializers.SerializerMethodField()
    lesson_count = serializers.IntegerField(read_only=True)
    cover_image = ImageUrlField(read_only=True)

    class Meta:
        model = Course
        fields = [
            'id', 'title', 'description', 'category', 'cover_image',
            'instructor_name', 'lesson_count', 'is_featured', 'created_at',
        ]

    def get_instructor_name(self, course):
        return display_name(course.instructor)


class MyCourseSerializer(CourseListSerializer):
    """A course card on the student's dashboard, with progress."""

    completed_count = serializers.IntegerField(read_only=True)
    progress = serializers.SerializerMethodField()

    class Meta(CourseListSerializer.Meta):
        fields = CourseListSerializer.Meta.fields + ['completed_count', 'progress']

    def get_progress(self, course):
        """Percent of lessons completed, 0 to 100."""
        if not course.lesson_count:
            return 0
        return round(100 * course.completed_count / course.lesson_count)


# ---------- Quizzes (student side) ----------

class ChoiceStudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Choice
        fields = ['id', 'text']  # is_correct is left out on purpose: never send answers


class QuestionStudentSerializer(serializers.ModelSerializer):
    choices = ChoiceStudentSerializer(many=True, read_only=True)
    image = ImageUrlField(read_only=True)

    class Meta:
        model = Question
        fields = ['id', 'text', 'image', 'choices']


class QuizStudentSerializer(serializers.ModelSerializer):
    lesson_id = serializers.IntegerField(read_only=True)
    lesson_title = serializers.CharField(source='lesson.title', read_only=True)
    questions = QuestionStudentSerializer(many=True, read_only=True)

    class Meta:
        model = Quiz
        fields = ['id', 'title', 'lesson_id', 'lesson_title', 'questions']


class AttemptSerializer(serializers.ModelSerializer):
    quiz_title = serializers.CharField(source='quiz.title', read_only=True)
    lesson_id = serializers.IntegerField(source='quiz.lesson_id', read_only=True)
    lesson_title = serializers.CharField(source='quiz.lesson.title', read_only=True)
    course_id = serializers.IntegerField(source='quiz.lesson.course_id', read_only=True)
    course_title = serializers.CharField(source='quiz.lesson.course.title', read_only=True)

    class Meta:
        model = Attempt
        fields = [
            'id', 'quiz_title', 'lesson_id', 'lesson_title',
            'course_id', 'course_title', 'score', 'total', 'taken_at',
        ]


# ---------- Instructors ----------

class InstructorCourseSerializer(serializers.ModelSerializer):
    """
    Counts come from the view's annotate(). category is written as an id.
    To upload a cover, send the form as multipart (a file field named cover_image);
    to remove it, PATCH {"cover_image": null}.
    """

    category = serializers.PrimaryKeyRelatedField(queryset=Category.objects.all())
    category_name = serializers.CharField(source='category.name', read_only=True)
    cover_image = ImageUrlField(required=False, allow_null=True)
    instructor_name = serializers.SerializerMethodField()
    unit_count = serializers.IntegerField(read_only=True)
    lesson_count = serializers.IntegerField(read_only=True)
    student_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Course
        fields = [
            'id', 'title', 'description', 'category', 'category_name', 'cover_image', 'instructor_name',
            'status', 'review_note', 'submitted_at', 'is_featured',
            'unit_count', 'lesson_count', 'student_count', 'created_at',
        ]
        # Instructors can't publish or feature a course by editing it: publishing
        # goes through POST .../status/ and the Admin's review.
        read_only_fields = ['status', 'review_note', 'submitted_at', 'is_featured']

    def get_instructor_name(self, course):
        return display_name(course.instructor)


class InstructorUnitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Unit
        fields = ['id', 'title', 'order']
        extra_kwargs = {'order': {'required': False}}  # left out = put it at the end


class InstructorLessonSerializer(serializers.ModelSerializer):
    has_quiz = serializers.SerializerMethodField()

    class Meta:
        model = Lesson
        fields = ['id', 'unit', 'title', 'content', 'order', 'has_quiz']
        extra_kwargs = {'order': {'required': False}, 'content': {'required': False, 'allow_blank': True}}

    def get_has_quiz(self, lesson):
        return hasattr(lesson, 'quiz')

    def validate_unit(self, unit):
        course = self.context['course']
        if unit is not None and unit.course_id != course.id:
            raise serializers.ValidationError('That unit belongs to a different course.')
        return unit


class LessonImageSerializer(serializers.ModelSerializer):
    """Upload as multipart: a file field named image, plus an optional caption."""

    image = ImageUrlField()
    markdown = serializers.CharField(read_only=True)  # the snippet to paste into the content

    class Meta:
        model = LessonImage
        fields = ['id', 'image', 'caption', 'markdown', 'uploaded_at']


# Quiz builder: the whole quiz (questions and choices, with the correct answers)
# is read and saved in one go. Question pictures are uploaded separately
# (InstructorQuestionImageView), because files can't travel inside JSON.

class BuilderChoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Choice
        fields = ['id', 'text', 'is_correct']
        read_only_fields = ['id']


class BuilderQuestionSerializer(serializers.ModelSerializer):
    # Send back the id you got from GET to keep that question's picture when saving
    id = serializers.IntegerField(required=False)
    image = ImageUrlField(read_only=True)
    choices = BuilderChoiceSerializer(many=True)

    class Meta:
        model = Question
        fields = ['id', 'text', 'image', 'choices']

    def validate_choices(self, choices):
        if len(choices) < 2:
            raise serializers.ValidationError('Give each question at least 2 choices.')
        if sum(1 for choice in choices if choice.get('is_correct')) != 1:
            raise serializers.ValidationError('Mark exactly one choice as correct.')
        return choices


class QuestionImageSerializer(serializers.ModelSerializer):
    """Upload as multipart: a file field named image."""

    image = ImageUrlField()

    class Meta:
        model = Question
        fields = ['id', 'image']
        read_only_fields = ['id']


class BuilderQuizSerializer(serializers.ModelSerializer):
    questions = BuilderQuestionSerializer(many=True)

    class Meta:
        model = Quiz
        fields = ['id', 'title', 'questions']
        read_only_fields = ['id']

    def validate_questions(self, questions):
        if not questions:
            raise serializers.ValidationError('Add at least one question.')
        return questions


# ---------- Admin panel ----------

class AdminUserSerializer(serializers.ModelSerializer):
    """One row in the admin panel's user list. The counts come from the view's annotate()."""

    name = serializers.SerializerMethodField()
    role = serializers.SerializerMethodField()
    enrollment_count = serializers.IntegerField(read_only=True)
    course_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = User
        fields = [
            'id', 'username', 'name', 'first_name', 'last_name', 'email', 'role', 'is_active',
            'date_joined', 'last_login', 'enrollment_count', 'course_count',
        ]

    def get_name(self, user):
        return display_name(user)

    def get_role(self, user):
        return get_role(user)


class AdminCourseSerializer(serializers.ModelSerializer):
    """
    A course as the Admin sees it. The Admin may change its instructor, feature it,
    and publish or unpublish it (approving a review goes through .../review/ instead).
    """

    instructor = serializers.PrimaryKeyRelatedField(queryset=User.objects.all())
    instructor_name = serializers.SerializerMethodField()
    category_name = serializers.CharField(source='category.name', read_only=True)
    cover_image = ImageUrlField(read_only=True)
    lesson_count = serializers.IntegerField(read_only=True)
    student_count = serializers.IntegerField(read_only=True)
    status = serializers.ChoiceField(choices=[Course.Status.DRAFT, Course.Status.PUBLISHED], required=False)

    class Meta:
        model = Course
        fields = [
            'id', 'title', 'category_name', 'cover_image', 'instructor', 'instructor_name',
            'status', 'review_note', 'submitted_at', 'is_featured',
            'lesson_count', 'student_count', 'created_at',
        ]
        read_only_fields = ['title', 'review_note', 'submitted_at', 'created_at']

    def get_instructor_name(self, course):
        return display_name(course.instructor)

    def validate_instructor(self, user):
        is_instructor = user.is_superuser or user.groups.filter(name='Instructor').exists()
        if not user.is_active or not is_instructor:
            raise serializers.ValidationError('Pick an active instructor account.')
        return user


class AdminCategorySerializer(serializers.ModelSerializer):
    course_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Category
        fields = ['id', 'name', 'course_count']

    def validate_name(self, name):
        name = name.strip()
        # "python" and "Python" would look like the same category in the catalog
        others = Category.objects.filter(name__iexact=name)
        if self.instance:
            others = others.exclude(pk=self.instance.pk)
        if others.exists():
            raise serializers.ValidationError('A category with this name already exists.')
        return name


class AdminActionSerializer(serializers.ModelSerializer):
    actor_name = serializers.SerializerMethodField()

    class Meta:
        model = AdminAction
        fields = ['id', 'actor_name', 'action', 'target', 'created_at']

    def get_actor_name(self, entry):
        return entry.actor.username if entry.actor else 'deleted account'
