from rest_framework import viewsets
from .models import TaskList
from .serializers import TaskListSerializer
from rest_framework.permissions import IsAuthenticated

class TaskListViewSet(viewsets.ModelViewSet):
    queryset = TaskList.objects.all()
    serializer_class = TaskListSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Mostrar solo listas de tableros del usuario
        return TaskList.objects.filter(board__owner=self.request.user)
