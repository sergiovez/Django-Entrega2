from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Task
from django.urls import reverse_lazy
from .forms import TaskForm
from accounts.models import User
from boards.models import Board
from django.db.models import Q
import csv
from django.http import HttpResponse, JsonResponse
from django.contrib.auth.decorators import login_required
from taggit.models import Tag


class TaskListView(ListView):
    model = Task
    template_name = 'task_list.html'
    context_object_name = 'object_list'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['users'] = User.objects.all()
        context['tags'] = Tag.objects.all()
        context['selected_tags'] = self.request.GET.getlist('tags')
        return context

    
    def get_queryset(self):
        qs = Task.objects.all()

        priority = self.request.GET.get('priority')
        if priority:
            qs = qs.filter(priority=priority)

        assigned_to = self.request.GET.get('assigned_to')
        if assigned_to:
            qs = qs.filter(assigned_to__id=assigned_to)

        tags = self.request.GET.getlist('tags')
        if tags:
            qs = qs.filter(tags__id__in=tags).distinct()

        search = self.request.GET.get('search')
        if search:
            qs = qs.filter(Q(title__icontains=search) | Q(tasklist__board__name__icontains=search))

        return qs

class TaskCreateView(CreateView):
    model = Task
    form_class = TaskForm
    template_name = 'task_form.html'
    success_url = reverse_lazy('tasks:list')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def form_valid(self, form):
        response = super().form_valid(form)

        new_tags = self.request.POST.get("new_tags", "")
        if new_tags:
            tag_list = [t.strip() for t in new_tags.split(",") if t.strip()]
            for tag_name in tag_list:
                self.object.tags.add(tag_name)

        return response


class TaskUpdateView(UpdateView):
    model = Task
    form_class = TaskForm
    template_name = 'task_form.html'
    success_url = reverse_lazy('tasks:list')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def form_valid(self, form):
        response = super().form_valid(form)

        self.object.tags.clear()
        new_tags = self.request.POST.get("new_tags", "")
        if new_tags:
            tag_list = [t.strip() for t in new_tags.split(",") if t.strip()]
            for tag_name in tag_list:
                self.object.tags.add(tag_name)

        return response



class TaskDeleteView(DeleteView):
    model = Task
    template_name = 'task_confirm_delete.html'
    success_url = reverse_lazy('tasks:list')


@login_required
def export_tasks_csv(request):
    tasks = Task.objects.filter(assigned_to=request.user)

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="tasks.csv"'

    writer = csv.writer(response)
    writer.writerow(['Título', 'Descripción', 'Lista', 'Prioridad', 'Tags', 'Fecha límite', 'Asignado a'])
    
    for task in tasks:
        tags = ", ".join([tag.name for tag in task.tags.all()])
        writer.writerow([task.title, task.description, task.tasklist.name, task.get_priority_display(), tags, task.due_date, task.assigned_to.username])

    return response

@login_required
def export_tasks_json(request):
    tasks = Task.objects.filter(assigned_to=request.user)
    data = []
    for task in tasks:
        data.append({
            "title": task.title,
            "description": task.description,
            "tasklist": task.tasklist.name,
            "priority": task.get_priority_display(),
            "tags": [tag.name for tag in task.tags.all()],
            "due_date": task.due_date.strftime('%Y-%m-%d'),
            "assigned_to": task.assigned_to.username,
        })
    return JsonResponse(data, safe=False)
