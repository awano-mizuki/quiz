from django.shortcuts import get_object_or_404, render, redirect
from models import User, Quiz

def index(request):
    quizzes = Quiz.objects.filter(is_deleted=False)
    user = User.objects.filter(is_delete=False)
    context = {
        "quizzes": quizzes,
        "user": user
    }
    return render(request, "main/index.html", context)

def quiz(request):
    return render()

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