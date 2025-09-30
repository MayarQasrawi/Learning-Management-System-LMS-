from rest_framework import serializers
from .models import Review

class ReviewSerializer(serializers.ModelSerializer):
    student = serializers.StringRelatedField(read_only=True)  # عرض اسم الطالب فقط

    class Meta:
        model = Review
        fields = ["id", "student", "course", "rating", "comment", "created_at", "updated_at"]
        read_only_fields = ["student", "created_at", "updated_at"]
