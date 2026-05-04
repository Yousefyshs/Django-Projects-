from django.contrib import admin

from .models import Participant, Submission, Suggestion


@admin.register(Participant)
class ParticipantAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "competition", "registered_at")
    search_fields = ("name", "email", "competition__title")


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ("participant", "competition", "review_status", "score", "is_winner", "submitted_at")
    list_filter = ("review_status", "is_winner", "competition")
    search_fields = ("participant__username", "competition__title", "submission_text")


@admin.register(Suggestion)
class SuggestionAdmin(admin.ModelAdmin):
    list_display = ("user", "created_at")
    search_fields = ("user__username", "content")
