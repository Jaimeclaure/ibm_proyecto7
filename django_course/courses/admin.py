from django.contrib import admin
from django.contrib.admin import ModelAdmin, TabularInline

from .models import Choice, Course, Lesson, Question, Submission


class ChoiceInline(TabularInline):
    model = Choice
    exclude = ("question",)
    extra = 2


class QuestionInline(TabularInline):
    model = Question
    exclude = ("lesson",)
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


admin.site.register(Course)
admin.site.register(Choice)
admin.site.register(Submission)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Lesson, LessonAdmin)
