from rest_framework import serializers
from .models import TaskList
from boards.models import Board

class TaskListSerializer(serializers.ModelSerializer):
    board = serializers.StringRelatedField()  

    class Meta:
        model = TaskList
        fields = ['id', 'name', 'board']
