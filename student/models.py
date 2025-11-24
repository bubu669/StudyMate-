from django.db import models
from django.conf import settings

class Doubt(models.Model):
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    question = models.TextField()
    attachment = models.FileField(upload_to="doubts/files/", blank=True, null=True)
    answer = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_solved = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.student.username} → {self.question[:30]}"
