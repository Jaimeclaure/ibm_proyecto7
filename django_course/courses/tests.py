from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Choice, Course, Lesson, Question, Submission


class ExamSubmissionTests(TestCase):
    def setUp(self):
        user_model = get_user_model()
        self.user = user_model.objects.create_user(
            username="student",
            password="test-password",
        )
        self.course = Course.objects.create(name="Django basics")
        self.lesson = Lesson.objects.create(
            course=self.course,
            title="Models",
        )
        self.question = Question.objects.create(
            lesson=self.lesson,
            text="Which option is correct?",
        )
        self.correct_choice = Choice.objects.create(
            question=self.question,
            text="Correct",
            is_correct=True,
        )
        self.incorrect_choice = Choice.objects.create(
            question=self.question,
            text="Incorrect",
            is_correct=False,
        )
        self.client.force_login(self.user)

    def test_submit_creates_course_enrollment_submission_and_selected_choices(self):
        response = self.client.post(
            reverse("courses:submit", args=(self.course.pk,)),
            {f"question_{self.question.pk}": self.correct_choice.pk},
        )

        submission = Submission.objects.get(course=self.course)
        self.assertRedirects(
            response,
            reverse(
                "courses:show_exam_result",
                args=(self.course.pk, submission.pk),
            ),
        )
        self.assertEqual(submission.enrollment.course, self.course)
        self.assertEqual(submission.enrollment.learner.user, self.user)
        self.assertEqual(
            list(submission.selected_choices.all()),
            [self.correct_choice],
        )

    def test_passing_result_shows_congratulations_and_answer_details(self):
        self.client.post(
            reverse("courses:submit", args=(self.course.pk,)),
            {f"question_{self.question.pk}": self.correct_choice.pk},
        )
        submission = Submission.objects.get(course=self.course)
        response = self.client.get(
            reverse(
                "courses:show_exam_result",
                args=(self.course.pk, submission.pk),
            )
        )

        self.assertContains(response, "Congratulations")
        self.assertContains(response, "Score: 1 / 1 (100%).")
        self.assertContains(response, self.question.text)
        self.assertContains(response, "Your answer: Correct")

    def test_each_exam_attempt_creates_a_new_submission(self):
        post_data = {
            f"question_{self.question.pk}": self.correct_choice.pk,
        }
        submit_url = reverse("courses:submit", args=(self.course.pk,))
        self.client.post(submit_url, post_data)
        self.client.post(
            submit_url,
            {f"question_{self.question.pk}": self.incorrect_choice.pk},
        )

        self.assertEqual(
            Submission.objects.filter(course=self.course).count(),
            2,
        )

    def test_result_requires_submission_to_belong_to_course_and_learner(self):
        self.client.post(
            reverse("courses:submit", args=(self.course.pk,)),
            {f"question_{self.question.pk}": self.correct_choice.pk},
        )
        submission = Submission.objects.get(course=self.course)
        other_course = Course.objects.create(name="Other course")

        response = self.client.get(
            reverse(
                "courses:show_exam_result",
                args=(other_course.pk, submission.pk),
            )
        )

        self.assertEqual(response.status_code, 404)

    def test_choice_from_another_question_is_rejected(self):
        other_question = Question.objects.create(
            lesson=self.lesson,
            text="Another question?",
        )
        other_choice = Choice.objects.create(
            question=other_question,
            text="Other answer",
            is_correct=True,
        )

        response = self.client.post(
            reverse("courses:submit", args=(self.course.pk,)),
            {f"question_{self.question.pk}": other_choice.pk},
        )

        self.assertEqual(response.status_code, 400)
        self.assertFalse(Submission.objects.exists())


class OnlineCourseAdminTests(TestCase):
    def test_admin_home_lists_all_course_models(self):
        user_model = get_user_model()
        admin_user = user_model.objects.create_superuser(
            username="admin",
            password="test-password",
        )
        self.client.force_login(admin_user)

        response = self.client.get(reverse("admin:index"))

        self.assertContains(response, "Authentication and Authorization")
        self.assertContains(response, "OnlineCourse")
        for model_label in (
            "Courses",
            "Lessons",
            "Questions",
            "Opciones",
            "Instructors",
            "Learners",
            "Enrollments",
            "Submissions",
        ):
            self.assertContains(response, model_label)
