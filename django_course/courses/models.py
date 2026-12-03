from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models


class Course(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ("name",)

    def __str__(self):
        return self.name


class Instructor(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="course_instructor",
    )
    bio = models.TextField(blank=True)

    def __str__(self):
        return str(self.user)


class Learner(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="course_learner",
    )

    def __str__(self):
        return str(self.user)


class Lesson(models.Model):
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="lessons",
    )
    title = models.CharField(max_length=200)
    content = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ("order", "pk")

    def __str__(self):
        return self.title


class Question(models.Model):
    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.CASCADE,
        related_name="questions",
    )
    text = models.TextField()

    def __str__(self):
        return self.text[:80]


class Choice(models.Model):
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="choices",
    )
    text = models.CharField(max_length=500)
    is_correct = models.BooleanField(default=False)

    class Meta:
        verbose_name = "Option"
        verbose_name_plural = "Opciones"

    def __str__(self):
        return self.text


class Enrollment(models.Model):
    learner = models.ForeignKey(
        Learner,
        on_delete=models.CASCADE,
        related_name="enrollments",
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="enrollments",
    )
    enrolled_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("learner", "course"),
                name="unique_enrollment_per_learner_course",
            ),
        ]

    def __str__(self):
        return f"{self.learner} - {self.course}"


class Submission(models.Model):
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="submissions",
    )
    enrollment = models.ForeignKey(
        Enrollment,
        on_delete=models.CASCADE,
        related_name="submissions",
    )
    selected_choices = models.ManyToManyField(
        Choice,
        related_name="submissions",
    )
    submitted_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        if self.course_id and self.enrollment_id:
            enrollment_course_id = self.enrollment.course_id
            if enrollment_course_id != self.course_id:
                raise ValidationError(
                    {"enrollment": "Enrollment must belong to this course."}
                )

    def __str__(self):
        return f"Submission {self.pk} - {self.course}"
