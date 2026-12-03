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

    def test_submit_scores_and_saves_the_selected_choice(self):
        response = self.client.post(
            reverse("courses:submit", args=(self.lesson.pk,)),
            {f"question_{self.question.pk}": self.correct_choice.pk},
        )

        self.assertRedirects(
            response,
            reverse("courses:show_exam_result", args=(1, 1)),
        )
        submission = Submission.objects.get(
            user=self.user,
            question=self.question,
        )
        self.assertEqual(submission.choice, self.correct_choice)

    def test_passing_result_shows_congratulations_and_answer_details(self):
        response = self.client.post(
            reverse("courses:submit", args=(self.lesson.pk,)),
            {f"question_{self.question.pk}": self.correct_choice.pk},
            follow=True,
        )

        self.assertContains(response, "Congratulations")
        self.assertContains(response, "Score: 1 / 1 (100%).")
        self.assertContains(response, self.question.text)
        self.assertContains(response, "Your answer: Correct")

    def test_resubmission_updates_the_existing_answer(self):
        Submission.objects.create(
            user=self.user,
            question=self.question,
            choice=self.incorrect_choice,
        )

        self.client.post(
            reverse("courses:submit", args=(self.lesson.pk,)),
            {f"question_{self.question.pk}": self.correct_choice.pk},
        )

        self.assertEqual(
            Submission.objects.get(user=self.user, question=self.question).choice,
            self.correct_choice,
        )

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
            reverse("courses:submit", args=(self.lesson.pk,)),
            {f"question_{self.question.pk}": other_choice.pk},
        )

        self.assertEqual(response.status_code, 400)
        self.assertFalse(Submission.objects.exists())
