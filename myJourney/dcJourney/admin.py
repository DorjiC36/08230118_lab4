from django.contrib import admin
from .models import Profile, Skill, LearningEntry, ProjectSnapshot

# Profile Admin
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

# Skill Admin
@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name', 'description')

# LearningEntry Admin
@admin.register(LearningEntry)
class LearningEntryAdmin(admin.ModelAdmin):
    list_display = ('title', 'date')
    search_fields = ('title', 'description')
    list_filter = ('date',)
    ordering = ('-date',)

# ProjectSnapshot Admin
@admin.register(ProjectSnapshot)
class ProjectSnapshotAdmin(admin.ModelAdmin):
    list_display = ('title', 'image')  # removed 'date'
    search_fields = ('title',)
    # removed list_filter and ordering for date
