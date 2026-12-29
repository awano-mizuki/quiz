from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("quiz/<int:quiz_id>/", views.quiz, name="quiz"),
    path("make/", views.make, name="make"),
    path("quiz/<int:quiz_id>/delete", views.quiz_delete, name="quiz_delete"),
    path("account/<int:user_id>", views.account, name="account"),
    path("signup/", views.signup, name="signup"),
    path("login/", views.login, name="login"),
    path("logout/", views.logout, name="logout"),
]