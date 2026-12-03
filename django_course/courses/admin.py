from django.contrib import admin
from django.contrib.admin import ModelAdmin, TabularInline

from .models import (
    Choice,
    Course,
    Enrollment,
    Instructor,
    Learner,
    Lesson,
    Question,
    Submission,
)


class ChoiceInline(TabularInline):
    model = Choice
    extra = 2


class QuestionInline(TabularInline):
    model = Question
    extra = 1
    show_change_link = True


class QuestionAdmin(ModelAdmin):
    list_display = ("text", "lesson")
    list_filter = ("lesson__course",)
    search_fields = ("text",)
    inlines = (ChoiceInline,)


class LessonAdmin(ModelAdmin):
    list_display = ("title", "course", "order")
    list_filter = ("course",)
    search_fields = ("title",)
    inlines = (QuestionInline,)


class EnrollmentAdmin(ModelAdmin):
    list_display = ("learner", "course", "enrolled_at")
    list_filter = ("course",)


class SubmissionAdmin(ModelAdmin):
    list_display = ("course", "enrollment", "submitted_at")
    list_filter = ("course",)


admin.site.register(Course)
admin.site.register(Instructor)
admin.site.register(Learner)
admin.site.register(Enrollment, EnrollmentAdmin)
admin.site.register(Choice)
admin.site.register(Submission, SubmissionAdmin)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Lesson, LessonAdmin)
