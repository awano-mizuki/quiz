from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    pass

class Quiz(models.Model):
    user = models.ForeignKey(User, related_name="quizs", on_delete=models.CASCADE)
    content = models.CharField(max_length=50)
    photo = models.ImageField(
        verbose_name="添付画像", upload_to="posts/", null=True, blank=True
    )
    created_at = models.DateTimeField(verbose_name="投稿日時", auto_now_add=True)
    class Meta:
        ordering = ["-created_at"]