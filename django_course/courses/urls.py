from django.urls import path

from . import views

app_name = "courses"

urlpatterns = [
    path("", views.course_list, name="course_list"),
    path(
        "courses/<int:course_id>/",
        views.course_details,
        name="course_details",
    ),
    path(
        "lessons/<int:lesson_id>/submit/",
        views.submit,
        name="submit",
    ),
    path(
        "results/<int:score>/<int:total>/",
        views.show_exam_result,
        name="show_exam_result",
    ),
]
