from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.http import HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Choice, Course, Enrollment, Learner, Question, Submission

PASSING_PERCENTAGE = 70


def course_list(request):
    courses = Course.objects.all()
    return render(request, "courses/course_list.html", {"courses": courses})


def course_details(request, course_id):
    course = get_object_or_404(
        Course.objects.prefetch_related("lessons__questions__choices"),
        pk=course_id,
    )
    has_questions = Question.objects.filter(lesson__course=course).exists()
    return render(
        request,
        "courses/course_details_bootstrap.html",
        {"course": course, "has_questions": has_questions},
    )


@login_required
@require_POST
def submit(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    questions = list(
        Question.objects.filter(lesson__course=course).prefetch_related("choices")
    )
    if not questions:
        return HttpResponseBadRequest("This course has no exam questions.")

    selected_choices = []
    for question in questions:
        choice_id = request.POST.get(f"question_{question.pk}")
        if choice_id is None:
            return HttpResponseBadRequest("Answer every course exam question.")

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
        selected_choices.append(choice)

    with transaction.atomic():
        learner, _ = Learner.objects.get_or_create(user=request.user)
        enrollment, _ = Enrollment.objects.get_or_create(
            learner=learner,
            course=course,
        )
        submission = Submission.objects.create(
            course=course,
            enrollment=enrollment,
        )
        submission.selected_choices.set(selected_choices)

    return redirect(
        "courses:show_exam_result",
        course_id=course.pk,
        submission_id=submission.pk,
    )


@login_required
def show_exam_result(request, course_id, submission_id):
    course = get_object_or_404(Course, pk=course_id)
    submission = get_object_or_404(
        Submission.objects.filter(
            course=course,
            enrollment__learner__user=request.user,
        )
        .select_related("course", "enrollment__learner__user")
        .prefetch_related("selected_choices"),
        pk=submission_id,
    )
    questions = list(
        Question.objects.filter(lesson__course=course).prefetch_related("choices")
    )
    selected_by_question = {
        choice.question_id: choice
        for choice in submission.selected_choices.all()
    }
    if not questions or len(selected_by_question) != len(questions):
        return HttpResponseBadRequest("Exam submission is incomplete.")

    results = []
    for question in questions:
        selected_choice = selected_by_question.get(question.pk)
        if selected_choice is None:
            return HttpResponseBadRequest("Exam submission is incomplete.")
        correct_choices = [
            choice for choice in question.choices.all() if choice.is_correct
        ]
        results.append(
            {
                "question": question,
                "selected_choice": selected_choice,
                "correct_choices": correct_choices,
                "is_correct": selected_choice.is_correct,
            }
        )

    total_questions = len(questions)
    score = sum(result["is_correct"] for result in results)
    grade = round(score * 100 / total_questions)
    return render(
        request,
        "courses/exam_result_bootstrap.html",
        {
            "course": course,
            "submission": submission,
            "grade": grade,
            "score": score,
            "total_questions": total_questions,
            "results": results,
            "passed": grade >= PASSING_PERCENTAGE,
        },
    )
