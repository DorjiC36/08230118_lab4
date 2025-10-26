from django.shortcuts import render
from .models import LearningEntry, ProjectSnapshot, Profile, Skill

def index(request):
    learning_entries = LearningEntry.objects.all().order_by('-date')
    project_snapshots = ProjectSnapshot.objects.all().order_by('-uploaded_at')
    return render(request, 'index.html', {
        'learning_entries': learning_entries,
        'project_snapshots': project_snapshots
    })

def about(request):
    profile = Profile.objects.first()  # assuming one profile
    skills = Skill.objects.all()
    return render(request, 'about.html', {
        'profile': profile,
        'skills': skills
    })
