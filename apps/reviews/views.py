from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from .models import Review
from .serializers import ReviewSerializer
from apps.enrollments.models import Enrollment
from .permissions import CanReviewCourse





class ReviewViewSet(viewsets.ModelViewSet):
    serializer_class = ReviewSerializer
    permission_classes = [CanReviewCourse]

    def get_queryset(self):
        course_id = self.kwargs.get("course_pk") or self.kwargs.get("course_id")
        if course_id:
            return Review.objects.filter(course_id=course_id)
        return Review.objects.all()

    def perform_create(self, serializer):
        course_id = self.kwargs.get("course_pk") or self.kwargs.get("course_id")
        
        # Check if student is enrolled
        if not Enrollment.objects.filter(student=self.request.user, course_id=course_id).exists():
            raise ValidationError("You must be enrolled in this course to review it.")
        
        # Check if student already reviewed this course
        if Review.objects.filter(student=self.request.user, course_id=course_id).exists():
            raise ValidationError("You have already reviewed this course.")
        
        serializer.save(student=self.request.user, course_id=course_id)