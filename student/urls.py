from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='student_dashboard'),
    path('doubts/', views.doubt_solver, name='doubt_solver'),
    path('notes/', views.notes, name='notes'),
    path('quizzes/', views.quizzes, name='quizzes'),
    path('groups/', views.groups, name='groups'),
    path('reminders/', views.reminders, name='reminders'),
]
