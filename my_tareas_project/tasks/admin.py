from django.contrib import admin
from .models import Task, Tag

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'tasklist', 'assigned_to', 'priority', 'status', 'due_date', 'position')
    list_filter = ('priority', 'status', 'tasklist')
    search_fields = ('title', 'description')
