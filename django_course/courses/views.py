from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.http import HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Choice, Course, Lesson, Submission

PASSING_PERCENTAGE = 70


def course_list(request):
    courses = Course.objects.all()
    return render(request, "courses/course_list.html", {"courses": courses})


def course_details(request, course_id):
    course = get_object_or_404(
        Course.objects.prefetch_related("lessons__questions__choices"),
        pk=course_id,
    )
    return render(
        request,
        "courses/course_details_bootstrap.html",
        {"course": course},
    )


@login_required
@require_POST
def submit(request, lesson_id):
    lesson = get_object_or_404(
        Lesson.objects.prefetch_related("questions__choices"),
        pk=lesson_id,
    )
    questions = list(lesson.questions.all())
    if not questions:
        return HttpResponseBadRequest("This lesson has no exam questions.")

    answers = []
    for question in questions:
        choice_id = request.POST.get(f"question_{question.pk}")
        if choice_id is None:
            return HttpResponseBadRequest("Answer every exam question.")

        try:
            choice_id = int(choice_id)
        except ValueError:
            return HttpResponseBadRequest("Invalid choice.")

        choice = next(
            (item for item in question.choices.all() if item.pk == choice_id),
            None,
        )
        if choice is None:
            return HttpResponseBadRequest(
                "The selected choice does not belong to this question."
            )
        answers.append((question, choice))

    score = sum(choice.is_correct for _, choice in answers)
    with transaction.atomic():
        for question, choice in answers:
            Submission.objects.update_or_create(
                user=request.user,
                question=question,
                defaults={"choice": choice},
            )

    request.session["last_exam_result"] = {
        "score": score,
        "total": len(questions),
        "question_ids": [question.pk for question, _ in answers],
    }
    return redirect(
        "courses:show_exam_result",
        score=score,
        total=len(questions),
    )


@login_required
def show_exam_result(request, score, total):
    result = request.session.get("last_exam_result")
    if (
        not isinstance(result, dict)
        or result.get("score") != score
        or result.get("total") != total
        or not isinstance(result.get("question_ids"), list)
        or len(result["question_ids"]) != total
    ):
        return HttpResponseBadRequest("Exam result is no longer available.")

    percentage = round(score * 100 / total) if total else 0
    submissions = (
        Submission.objects.filter(
            user=request.user,
            question_id__in=result["question_ids"],
        )
        .select_related("question", "choice")
        .prefetch_related("question__choices")
    )
    submissions_by_question = {
        submission.question_id: submission for submission in submissions
    }
    if len(submissions_by_question) != total:
        return HttpResponseBadRequest("Exam result is no longer available.")

    answers = []
    for question_id in result["question_ids"]:
        submission = submissions_by_question[question_id]
        correct_choices = [
            choice
            for choice in submission.question.choices.all()
            if choice.is_correct
        ]
        answers.append(
            {
                "question": submission.question,
                "selected_choice": submission.choice,
                "correct_choices": correct_choices,
                "is_correct": submission.choice.is_correct,
            }
        )

    return render(
        request,
        "courses/exam_result.html",
        {
            "score": score,
            "total": total,
            "percentage": percentage,
            "passed": percentage >= PASSING_PERCENTAGE,
            "answers": answers,
        },
    )
