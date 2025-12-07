from django.db import models
from tasklists.models import TaskList
from accounts.models import User
from taggit.managers import TaggableManager

class Task(models.Model):
    PRIORITY_CHOICES = [
        ('low', 'Baja'),
        ('medium', 'Media'),
        ('high', 'Alta'),
    ]

    STATUS_CHOICES = [
        ('todo', 'Pendiente'),
        ('in_progress', 'En curso'),
        ('done', 'Completada'),
    ]

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    tasklist = models.ForeignKey(TaskList, on_delete=models.CASCADE, related_name='tasks')
    assigned_to = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='tasks')
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium')


    tags = TaggableManager(blank=True)
    due_date = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='todo')
    position = models.PositiveIntegerField(default=0)  # Para mover dentro de la lista
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['position']

    def __str__(self):
        return self.title


class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)
    color = models.CharField(max_length=7, default="#000000") 
    def __str__(self):
        return self.name
