from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Enrollment
from .serializers import EnrollmentSerializer
from apps.courses.models import Course
from .permissions import EnrollmentPermission


class EnrollmentViewSet(viewsets.ViewSet):
    permission_classes = [EnrollmentPermission]

    def list(self, request):
        # Students see their own enrollments
        if request.user.role == 'student':
            enrollments = Enrollment.objects.filter(student=request.user)
        
        # Instructors see enrollments for their courses
        elif request.user.role == 'instructor':
            enrollments = Enrollment.objects.filter(course__created_by=request.user)
        
        # Admins see all enrollments
        else:
            enrollments = Enrollment.objects.all()
        
        serializer = EnrollmentSerializer(enrollments, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=["post"])
    def enroll(self, request, pk=None):
        try:
            course = Course.objects.get(pk=pk)
        except Course.DoesNotExist:
            return Response({"detail": "Course not found."}, status=status.HTTP_404_NOT_FOUND)

        enrollment, created = Enrollment.objects.get_or_create(
            student=request.user, course=course
        )

        if not created:
            return Response({"detail": "Already enrolled."}, status=status.HTTP_400_BAD_REQUEST)

        serializer = EnrollmentSerializer(enrollment)
        return Response(serializer.data, status=status.HTTP_201_CREATED)