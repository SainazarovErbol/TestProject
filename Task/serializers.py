from django.contrib.auth.models import User
from .models import Task
from rest_framework import serializers

class TaskSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source='owner.username')

    class Meta:
        model = Task
        fields = ['__all__']