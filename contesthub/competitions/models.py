from django.db import models
from django.contrib.auth.models import User


class Competition(models.Model):
    class SubmissionType(models.TextChoices):
        TEXT = "text", "نص"
        IMAGE = "image", "صورة"
        VIDEO = "video", "فيديو"
        FILE = "file", "ملف"

    class Status(models.TextChoices):
        DRAFT = "draft", "مسودة"
        ACTIVE = "active", "نشطة"
        ENDED = "ended", "منتهية"
        RESULTS = "results", "تم إعلان النتائج"

    organizer = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    conditions = models.TextField()
    rules = models.TextField(blank=True)
    prize = models.CharField(max_length=200)
    prizes = models.TextField(blank=True)
    image = models.ImageField(upload_to='competitions/', null=True, blank=True)
    start_date = models.DateField()
    end_date = models.DateField()
    is_active = models.BooleanField(default=True)
    submission_type = models.CharField(
        max_length=20,
        choices=SubmissionType.choices,
        default=SubmissionType.FILE,
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.DRAFT,
    )
    results_announced_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
