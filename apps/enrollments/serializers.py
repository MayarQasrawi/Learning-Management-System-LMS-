from rest_framework import serializers
from .models import Enrollment

class EnrollmentSerializer(serializers.ModelSerializer):
    course_id = serializers.IntegerField(source="course.id", read_only=True)

    class Meta:
        model = Enrollment
        fields = ["course_id", "student", "created_at", "updated_at"]
        read_only_fields = ["student", "created_at", "updated_at"]
