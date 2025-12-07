from django.urls import path
from .views import BoardListView, BoardCreateView, BoardUpdateView, BoardDeleteView

app_name = 'boards'

urlpatterns = [
    path('', BoardListView.as_view(), name='list'),
    path('create/', BoardCreateView.as_view(), name='create'),
    path('<int:pk>/edit/', BoardUpdateView.as_view(), name='edit'),
    path('<int:pk>/delete/', BoardDeleteView.as_view(), name='delete'),
]