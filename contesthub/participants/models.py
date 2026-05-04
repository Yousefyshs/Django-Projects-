from django.db import models
from django.contrib.auth.models import User
from competitions.models import Competition


class Participant(models.Model):
    competition = models.ForeignKey(
        Competition,
        on_delete=models.CASCADE,
        related_name='participants'
    )
    name = models.CharField(max_length=150)
    email = models.EmailField()
    registered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Submission(models.Model):
    class ReviewStatus(models.TextChoices):
        PENDING = "pending", "قيد المراجعة"
        ACCEPTED = "accepted", "مقبولة"
        REJECTED = "rejected", "مرفوضة"

    competition = models.ForeignKey(
        Competition,
        on_delete=models.CASCADE,
        related_name="submissions",
    )
    participant = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="submissions",
    )
    submission_text = models.TextField(blank=True)
    submission_file = models.FileField(upload_to="submissions/", blank=True, null=True)
    external_link = models.URLField(blank=True)
    score = models.PositiveIntegerField(blank=True, null=True)
    review_status = models.CharField(
        max_length=20,
        choices=ReviewStatus.choices,
        default=ReviewStatus.PENDING,
    )
    is_winner = models.BooleanField(default=False)
    reviewed_at = models.DateTimeField(blank=True, null=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-submitted_at"]
        unique_together = ("competition", "participant")

    def __str__(self):
        return f"{self.participant.username} - {self.competition.title}"


class Suggestion(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="suggestions",
    )
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"اقتراح {self.user.username}"
