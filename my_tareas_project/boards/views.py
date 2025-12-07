from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Board
from .forms import BoardForm 
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q

class BoardListView(LoginRequiredMixin, ListView):
    model = Board
    template_name = "board_list.html"
    context_object_name = "boards"

    def get_queryset(self):
        user = self.request.user
        return Board.objects.filter(Q(owner=user) | Q(members=user)).distinct()


class BoardCreateView(LoginRequiredMixin, CreateView):
    model = Board
    form_class = BoardForm
    template_name = "board_form.html"
    success_url = reverse_lazy("boards:list")

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class BoardUpdateView(LoginRequiredMixin, UpdateView):
    model = Board
    form_class = BoardForm
    template_name = "board_form.html"
    success_url = reverse_lazy("boards:list")


class BoardDeleteView(LoginRequiredMixin, DeleteView):
    model = Board
    template_name = "board_confirm_delete.html"
    success_url = reverse_lazy("boards:list")
