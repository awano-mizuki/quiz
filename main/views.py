from django.shortcuts import get_object_or_404, render, redirect
from django.db.models import F
from .models import User, Quiz

def quiz(request, quiz_id):
    user = Quiz.objects.get(pk=user)
    quiz = get_object_or_404(Quiz, pk=quiz_id, is_delete=False)
    Quiz.objects.filter(pk=quiz.pk).update(
        view_count=F("view_count") + 1
    )
    context = {
        "user": user,
        "quiz": quiz
    }
    quiz.refresh_from_db()

    return render(request, "main/quiz.html", context)

def index(request):
    quizzes = Quiz.objects.filter(is_deleted=False)
    user = User.objects.filter(is_delete=False)
    sort = request.GET.get("sort", "new")
    if sort == "popular":
        quizzes.order_by("-view_count", "-created_at")
    if sort == "old":
        quizzes.order_by("-created_at")
    if sort == "new":
        sort = "new"
        quizzes.order_by("created_at")
    context = {
        "quizzes": quizzes,
        "user": user
    }
    return render(request, "main/index.html", context)


def make(request):
    return render()

def quiz_delete(request):
    return redirect()

def account(request):
    return render()

def signup(request):
    return render()

def login(request):
    return render()

def logout(request):
    return render()