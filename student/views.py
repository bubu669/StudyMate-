from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Doubt
from .forms import DoubtForm


@login_required
def dashboard(request):
    return render(request, 'student_dashboard.html')


@login_required
def doubt_solver(request):
    if request.method == "POST":
        form = DoubtForm(request.POST, request.FILES)  # 👈 IMPORTANT
        if form.is_valid():
            doubt = form.save(commit=False)
            doubt.student = request.user
            doubt.save()
            return redirect('doubt_solver')
    else:
        form = DoubtForm()

    doubts = Doubt.objects.filter(student=request.user).order_by('-created_at')
    return render(request, "doubt_solver.html", {'form': form, 'doubts': doubts})


@login_required
def notes(request):
    return render(request, "notes.html")


@login_required
def quizzes(request):
    return render(request, "quizzes.html")


@login_required
def groups(request):
    return render(request, "groups.html")


@login_required
def reminders(request):
    return render(request, "reminders.html")
