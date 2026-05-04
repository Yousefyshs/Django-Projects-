from django.contrib import admin
from .models import Competition


@admin.register(Competition)
class CompetitionAdmin(admin.ModelAdmin):
    list_display = ("title", "organizer", "submission_type", "status", "start_date", "end_date", "is_active")
    list_filter = ("status", "submission_type", "is_active", "start_date", "end_date")
    search_fields = ("title", "description", "organizer__username")
