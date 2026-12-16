from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers

from .models import Attempt, Category, Choice, Course, Lesson, Question, Quiz, Unit
from .permissions import get_role

User = get_user_model()


def display_name(user):
    """'First Last' if the user gave a name, otherwise their username."""
    if user is None:
        return None
    return user.get_full_name() or user.username


# ---------- Accounts ----------

class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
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

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        user.groups.add(Group.objects.get_or_create(name='Student')[0])  # every new account is a Student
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

    class Meta:
        model = Course
        fields = ['id', 'title', 'description', 'category', 'instructor_name', 'lesson_count', 'created_at']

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

    class Meta:
        model = Question
        fields = ['id', 'text', 'choices']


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
    """Counts come from the view's annotate(). category is written as an id."""

    category = serializers.PrimaryKeyRelatedField(queryset=Category.objects.all())
    category_name = serializers.CharField(source='category.name', read_only=True)
    instructor_name = serializers.SerializerMethodField()
    unit_count = serializers.IntegerField(read_only=True)
    lesson_count = serializers.IntegerField(read_only=True)
    student_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Course
        fields = [
            'id', 'title', 'description', 'category', 'category_name', 'instructor_name',
            'is_published', 'unit_count', 'lesson_count', 'student_count', 'created_at',
        ]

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


# Quiz builder: the whole quiz (questions and choices, with the correct answers)
# is read and saved in one go.

class BuilderChoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Choice
        fields = ['id', 'text', 'is_correct']
        read_only_fields = ['id']


class BuilderQuestionSerializer(serializers.ModelSerializer):
    choices = BuilderChoiceSerializer(many=True)

    class Meta:
        model = Question
        fields = ['id', 'text', 'choices']
        read_only_fields = ['id']

    def validate_choices(self, choices):
        if len(choices) < 2:
            raise serializers.ValidationError('Give each question at least 2 choices.')
        if sum(1 for choice in choices if choice.get('is_correct')) != 1:
            raise serializers.ValidationError('Mark exactly one choice as correct.')
        return choices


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
