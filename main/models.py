from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    user_image = models.ImageField(
        verbose_name="プロフィール画像", upload_to="posts/", null=True, blank=True
    )
    is_deleted = models.BooleanField(verbose_name="削除済み", default=False)

class Quiz(models.Model):
    user = models.ForeignKey(User, related_name="quizs", on_delete=models.CASCADE)
    content = models.CharField(max_length=50)
    photo = models.ImageField(
        verbose_name="添付画像", upload_to="posts/", null=True, blank=True
    )
    created_at = models.DateTimeField(verbose_name="投稿日時", auto_now_add=True)
    is_deleted = models.BooleanField(verbose_name="削除済み", default=False)
    view_count = models.PositiveIntegerField(default=0)
    class Meta:
        ordering = ["-created_at"]