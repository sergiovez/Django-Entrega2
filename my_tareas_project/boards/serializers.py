from rest_framework import serializers
from .models import Board
from accounts.models import User

class BoardSerializer(serializers.ModelSerializer):
    owner = serializers.StringRelatedField(read_only=True) 

    class Meta:
        model = Board
        fields = ['id', 'name', 'description', 'owner']
