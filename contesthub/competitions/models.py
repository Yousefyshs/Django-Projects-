from django.db import models
from django.contrib.auth.models import User

class Competition(models.Model):
    organizer = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    conditions = models.TextField()
    prize = models.CharField(max_length=200)
    image = models.ImageField(upload_to='competitions/', null=True, blank=True)
    start_date = models.DateField()
    end_date = models.DateField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title