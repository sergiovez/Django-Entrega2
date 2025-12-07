from django.urls import path
from .views import TaskListListView, TaskListCreateView, TaskListUpdateView, TaskListDeleteView

app_name = 'tasklists'

urlpatterns = [
    path('', TaskListListView.as_view(), name='list'),
    path('create/', TaskListCreateView.as_view(), name='create'),
    path('update/<int:pk>/', TaskListUpdateView.as_view(), name='update'),
    path('delete/<int:pk>/', TaskListDeleteView.as_view(), name='delete'),
]
