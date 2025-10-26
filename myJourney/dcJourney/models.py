from django.db import models

# Create your models here.
# Learning Highlights for Index Page
class LearningEntry(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateField()  # e.g., "2025-10-26"

    def __str__(self):
        return self.title

# Project Snapshots for Index Page
class ProjectSnapshot(models.Model):
    title = models.CharField(max_length=200, blank=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='project_snapshots/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title or f"Snapshot {self.id}"

# About Me Profile
class Profile(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField()
    profile_image = models.ImageField(upload_to='profiles/')
    
    def __str__(self):
        return self.name

# Skills for About Page
class Skill(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.name
