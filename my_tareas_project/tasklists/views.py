from django.shortcuts import get_object_or_404
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.db.models import Q

from .models import TaskList
from boards.models import Board


class TaskListListView(LoginRequiredMixin, ListView):
    model = TaskList
    template_name = 'tasklist_list.html'
    context_object_name = "tasklists"

    def get_queryset(self):
        user = self.request.user

        # Mostrar solo TaskLists de tableros donde el usuario sea owner o miembro
        return TaskList.objects.filter(
            Q(board__owner=user) | Q(board__members=user)
        ).select_related("board").distinct()
        


class TaskListCreateView(LoginRequiredMixin, CreateView):
    model = TaskList
    fields = ['name', 'board']
    template_name = 'tasklist_form.html'
    success_url = reverse_lazy('tasklists:list')

    def get_form(self):
        form = super().get_form()
        user = self.request.user

        # Filtrar los tableros disponibles para este usuario
        form.fields['board'].queryset = Board.objects.filter(
            Q(owner=user) | Q(members=user)
        ).distinct()

        return form


class TaskListUpdateView(LoginRequiredMixin, UpdateView):
    model = TaskList
    fields = ['name', 'board']
    template_name = 'tasklist_form.html'
    success_url = reverse_lazy('tasklists:list')

    def get_form(self):
        form = super().get_form()
        user = self.request.user

        # Igual que en Create, filtramos tableros
        form.fields['board'].queryset = Board.objects.filter(
            Q(owner=user) | Q(members=user)
        ).distinct()

        return form


class TaskListDeleteView(LoginRequiredMixin, DeleteView):
    model = TaskList
    template_name = 'tasklist_confirm_delete.html'
    success_url = reverse_lazy('tasklists:list')
