from rest_framework import serializers
from .models import Progress

class ProgressSerializer(serializers.ModelSerializer):
    lesson_id = serializers.IntegerField(source="lesson.id", read_only=True)
    lesson_title = serializers.CharField(source="lesson.title", read_only=True)
    completed = serializers.BooleanField()

    class Meta:
        model = Progress
        fields = ["id", "lesson_id", "lesson_title", "completed"]
