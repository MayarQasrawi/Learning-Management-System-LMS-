from rest_framework import serializers
from .models import Course, Category


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"


class CourseSerializer(serializers.ModelSerializer):
    avg_rating = serializers.FloatField(read_only=True)
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(), source="category", write_only=True
    )
    created_by = serializers.StringRelatedField(read_only=True)  


    class Meta:
        model = Course
        fields = ["id", "title", "description", "category", "category_id", "level", 'avg_rating',"created_by", "created_at", "updated_at"]
        read_only_fields = ("created_by","category")
