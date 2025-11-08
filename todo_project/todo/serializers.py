from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    like_count = serializers.SerializerMethodField()

    class Meta:
        model = Task 
        fields = ["title", "description", "is_active", "like_count"]


    def get_like_count(self, obj):
        return obj.task_likes.count()
