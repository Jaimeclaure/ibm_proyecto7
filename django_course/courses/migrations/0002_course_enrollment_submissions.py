from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


def associate_existing_submissions(apps, schema_editor):
    database = schema_editor.connection.alias
    Learner = apps.get_model("courses", "Learner")
    Enrollment = apps.get_model("courses", "Enrollment")
    Submission = apps.get_model("courses", "Submission")
    SelectedChoice = Submission.selected_choices.through

    submissions = (
        Submission.objects.using(database)
        .select_related("user", "question__lesson", "choice")
        .all()
    )
    for submission in submissions.iterator():
        learner, _ = Learner.objects.using(database).get_or_create(
            user_id=submission.user_id
        )
        course_id = submission.question.lesson.course_id
        enrollment, _ = Enrollment.objects.using(database).get_or_create(
            learner_id=learner.pk,
            course_id=course_id,
        )
        submission.course_id = course_id
        submission.enrollment_id = enrollment.pk
        submission.save(update_fields=("course", "enrollment"))
        SelectedChoice.objects.using(database).get_or_create(
            submission_id=submission.pk,
            choice_id=submission.choice_id,
        )


class Migration(migrations.Migration):
    dependencies = [
        ("courses", "0001_initial"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="Instructor",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("bio", models.TextField(blank=True)),
                (
                    "user",
                    models.OneToOneField(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="course_instructor",
                        to=settings.AUTH_USER_MODEL,
                    ),
                ),
            ],
        ),
        migrations.CreateModel(
            name="Learner",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                (
                    "user",
                    models.OneToOneField(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="course_learner",
                        to=settings.AUTH_USER_MODEL,
                    ),
                ),
            ],
        ),
        migrations.CreateModel(
            name="Enrollment",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("enrolled_at", models.DateTimeField(auto_now_add=True)),
                (
                    "course",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="enrollments",
                        to="courses.course",
                    ),
                ),
                (
                    "learner",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="enrollments",
                        to="courses.learner",
                    ),
                ),
            ],
        ),
        migrations.AddConstraint(
            model_name="enrollment",
            constraint=models.UniqueConstraint(
                fields=("learner", "course"),
                name="unique_enrollment_per_learner_course",
            ),
        ),
        migrations.AddField(
            model_name="submission",
            name="course",
            field=models.ForeignKey(
                null=True,
                on_delete=django.db.models.deletion.CASCADE,
                related_name="submissions",
                to="courses.course",
            ),
        ),
        migrations.AddField(
            model_name="submission",
            name="enrollment",
            field=models.ForeignKey(
                null=True,
                on_delete=django.db.models.deletion.CASCADE,
                related_name="submissions",
                to="courses.enrollment",
            ),
        ),
        migrations.AddField(
            model_name="submission",
            name="selected_choices",
            field=models.ManyToManyField(
                related_name="submissions",
                to="courses.choice",
            ),
        ),
        migrations.AlterModelOptions(
            name="choice",
            options={
                "verbose_name": "Option",
                "verbose_name_plural": "Opciones",
            },
        ),
        migrations.RunPython(
            associate_existing_submissions,
            migrations.RunPython.noop,
        ),
        migrations.RemoveConstraint(
            model_name="submission",
            name="unique_submission_per_user_question",
        ),
        migrations.RemoveField(
            model_name="submission",
            name="choice",
        ),
        migrations.RemoveField(
            model_name="submission",
            name="question",
        ),
        migrations.RemoveField(
            model_name="submission",
            name="user",
        ),
        migrations.AlterField(
            model_name="submission",
            name="course",
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                related_name="submissions",
                to="courses.course",
            ),
        ),
        migrations.AlterField(
            model_name="submission",
            name="enrollment",
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                related_name="submissions",
                to="courses.enrollment",
            ),
        ),
        migrations.AlterField(
            model_name="submission",
            name="submitted_at",
            field=models.DateTimeField(auto_now_add=True),
        ),
    ]
