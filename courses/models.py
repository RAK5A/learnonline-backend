from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.db import models

MAX_IMAGE_MB = 5


def validate_image_size(image):
    if image.size > MAX_IMAGE_MB * 1024 * 1024:
        raise ValidationError(f'The picture is too big. The limit is {MAX_IMAGE_MB} MB.')


# Every picture field uses these: JPG, PNG or WebP only, at most MAX_IMAGE_MB.
# (ImageField also checks with Pillow that the file really is a picture.)
IMAGE_VALIDATORS = [
    FileExtensionValidator(['jpg', 'jpeg', 'png', 'webp']),
    validate_image_size,
]


class Category(models.Model):
    """A course topic, such as "Programming". Only the Admin creates these."""

    name = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ['name']
        verbose_name_plural = 'categories'

    def __str__(self):
        return self.name


class Course(models.Model):
    class Status(models.TextChoices):
        """
        Draft -> (instructor submits) -> Pending -> (Admin approves) -> Published.
        The Admin can send a pending course back to Draft with a review_note.
        """

        DRAFT = 'draft', 'Draft'
        PENDING = 'pending', 'Waiting for review'
        PUBLISHED = 'published', 'Published'

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    # PROTECT: a category that still has courses can't be deleted by accident.
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='courses')
    # SET_NULL: if an instructor account is deleted, the course and the
    # students' records stay. The admin form still requires an instructor.
    instructor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='courses_taught',
    )
    # Optional. Courses without a picture show a generated gradient cover.
    cover_image = models.ImageField(upload_to='covers/', blank=True, validators=IMAGE_VALIDATORS)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.DRAFT)  # new courses start as drafts
    review_note = models.TextField(blank=True)  # the Admin's reason for sending a course back
    submitted_at = models.DateTimeField(null=True, blank=True)  # when it was last sent for review
    is_featured = models.BooleanField(default=False)  # only the Admin sets this; shown on the home page
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    @property
    def is_published(self):
        return self.status == self.Status.PUBLISHED

    def __str__(self):
        return self.title


class Unit(models.Model):
    """A chapter of a course."""

    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='units')
    title = models.CharField(max_length=200)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return f'{self.course.title}: {self.title}'


class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons')
    # SET_NULL: deleting a unit keeps its lessons; they show under "Other lessons".
    unit = models.ForeignKey(
        Unit,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='lessons',
    )
    title = models.CharField(max_length=200)
    content = models.TextField()
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def clean(self):
        if self.unit_id and self.course_id and self.unit.course_id != self.course_id:
            raise ValidationError({'unit': 'The unit must belong to the same course as the lesson.'})

    def __str__(self):
        return f'{self.course.title}: {self.title}'


class LessonImage(models.Model):
    """
    A picture uploaded for a lesson. It shows up wherever its Markdown snippet,
    like ![CPU](/media/lessons/cpu.jpg), is pasted into the lesson's content.
    """

    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='lessons/', validators=IMAGE_VALIDATORS)
    caption = models.CharField(max_length=200, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['id']

    @property
    def markdown(self):
        """The snippet to paste into the lesson content."""
        return f'![{self.caption}]({self.image.url})' if self.image else ''

    def __str__(self):
        return self.caption or self.image.name


class Quiz(models.Model):
    """One quiz per lesson. There is no course-wide quiz."""

    lesson = models.OneToOneField(Lesson, on_delete=models.CASCADE, related_name='quiz')
    title = models.CharField(max_length=200)

    class Meta:
        verbose_name_plural = 'quizzes'

    def __str__(self):
        return self.title


class Question(models.Model):
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='questions')
    text = models.CharField(max_length=500)
    # Optional, for questions like "Which component is this?"
    image = models.ImageField(upload_to='questions/', blank=True, validators=IMAGE_VALIDATORS)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return self.text


class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='choices')
    text = models.CharField(max_length=200)
    is_correct = models.BooleanField(default=False)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return self.text


class Enrollment(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='enrollments'
    )
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    enrolled_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['student', 'course'], name='unique_enrollment'),
        ]

    def __str__(self):
        return f'{self.student} in {self.course}'


class LessonProgress(models.Model):
    """Exists when a student has marked a lesson complete."""

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='lesson_progress'
    )
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='progress')
    completed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'lesson progress'
        constraints = [
            models.UniqueConstraint(fields=['student', 'lesson'], name='unique_lesson_progress'),
        ]

    def __str__(self):
        return f'{self.student} finished {self.lesson}'


class Attempt(models.Model):
    """One try at a quiz. Students may retake quizzes, so there can be many."""

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='attempts'
    )
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='attempts')
    score = models.PositiveIntegerField()
    total = models.PositiveIntegerField()
    taken_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-taken_at']

    def __str__(self):
        return f'{self.student}: {self.score}/{self.total} on {self.quiz}'


class AdminAction(models.Model):
    """
    The activity log: one row for each change made in the admin panel.
    target is plain text (a username or course title), so the entry still
    reads correctly after the user or course is renamed.
    """

    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='admin_actions'
    )
    action = models.CharField(max_length=200)
    target = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at', '-id']

    def __str__(self):
        return f'{self.actor} {self.action}: {self.target}'
