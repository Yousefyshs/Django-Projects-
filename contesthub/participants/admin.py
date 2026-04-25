from django.contrib import admin

from .models import Participant


@admin.register(Participant)
class ParticipantAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "competition", "registered_at")
    search_fields = ("name", "email", "competition__title")
