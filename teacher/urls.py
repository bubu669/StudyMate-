from django.urls import path
from . import views

urlpatterns = [
    path("dashboard/", views.dashboard, name="teacher_dashboard"),

    path("doubts/", views.teacher_doubts, name="teacher_doubts"),
    path("answer/<int:pk>/", views.answer_doubt, name="answer_doubt"),

    path("classes/", views.classes, name="classes"),
    path("assignments/", views.assignments, name="assignment"),
    path("notes_provider/", views.notes_provider, name="notes_provider"),
    path("quiz_maker/", views.quiz_maker, name="quiz_maker"),
    path("reminders/", views.reminders, name="reminders"),
    path("rewards/", views.rewards, name="rewards"),
    path("analytics/", views.analytics, name="analytics"),
    path("settings/", views.settings, name="settings"),
    path("students/", views.students, name="students"),
]
