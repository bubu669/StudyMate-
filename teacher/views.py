from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from student.models import Doubt
from .forms import AnswerForm


# ------------ MAIN DASHBOARD ------------
@login_required
def dashboard(request):
    return render(request, "teacher_dashboard.html")


# ------------ DOUBT LIST (PENDING) ------------
@login_required
def teacher_doubts(request):
    doubts = Doubt.objects.filter(is_solved=False).order_by('-created_at')
    return render(request, "teacher_doubtsolver.html", {
        "doubts": doubts
    })


# ------------ ANSWER A SPECIFIC DOUBT ------------
@login_required
def answer_doubt(request, pk):
    doubt = get_object_or_404(Doubt, pk=pk)

    if request.method == "POST":
        form = AnswerForm(request.POST, instance=doubt)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.is_solved = True
            obj.save()
            return redirect("teacher_doubts")
    else:
        form = AnswerForm(instance=doubt)

    return render(request, "teacher_answer.html", {
        "doubt": doubt,
        "form": form,
    })


# ------------ OTHER TEACHER PAGES ------------
@login_required
def classes(request):
    return render(request, "teacher_classes.html")

@login_required
def assignments(request):
    return render(request, "teacher_assignments.html")

@login_required
def notes_provider(request):
    return render(request, "teacher_notes.html")

@login_required
def quiz_maker(request):
    return render(request, "teacher_quizmaker.html")

@login_required
def reminders(request):
    return render(request, "teacher_reminders.html")

@login_required
def rewards(request):
    return render(request, "teacher_rewards.html")

@login_required
def analytics(request):
    return render(request, "teacher_analytics.html")

@login_required
def settings(request):
    return render(request, "teacher_settings.html")

@login_required
def students(request):
    return render(request, "teacher_students.html")
