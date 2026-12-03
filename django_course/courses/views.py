from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.http import HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Choice, Course, Lesson, Submission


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
    }
    return redirect(
        "courses:show_exam_result",
        score=score,
        total=len(questions),
    )


@login_required
def show_exam_result(request, score, total):
    result = request.session.get("last_exam_result")
    if result != {"score": score, "total": total}:
        return HttpResponseBadRequest("Exam result is no longer available.")

    percentage = round(score * 100 / total) if total else 0
    return render(
        request,
        "courses/exam_result.html",
        {
            "score": score,
            "total": total,
            "percentage": percentage,
        },
    )
