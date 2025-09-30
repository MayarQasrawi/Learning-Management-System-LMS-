from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Progress
from .serializers import ProgressSerializer
from .permissions import ProgressPermission
from apps.enrollments.models import Enrollment
from apps.lessons.models import Lesson
from apps.courses.models import Course


class ProgressViewSet(viewsets.ViewSet):
    serializer_class = ProgressSerializer
    permission_classes = [ProgressPermission]

    def get_enrollment(self, user, course):
        """Helper to get enrollment or return None."""
        try:
            return Enrollment.objects.get(student=user, course=course)
        except Enrollment.DoesNotExist:
            return None

    @action(detail=True, methods=["post"], url_path="complete")
    def complete_lesson(self, request, lesson_id=None):
        # Only students can mark lessons as complete
        if request.user.role != 'student':
            return Response( "Only students can complete lessons.", status=status.HTTP_403_FORBIDDEN)
        
        try:
            lesson = Lesson.objects.get(id=lesson_id)
        except Lesson.DoesNotExist:
            return Response("Lesson not found.", status=status.HTTP_404_NOT_FOUND)

        enrollment = self.get_enrollment(request.user, lesson.course)
        if not enrollment:
            return Response("You are not enrolled in this course.", status=status.HTTP_403_FORBIDDEN)

        progress, _ = Progress.objects.get_or_create(enrollment=enrollment, lesson=lesson)
        progress.completed = True
        progress.save()

        return Response(ProgressSerializer(progress).data, status=status.HTTP_200_OK)

    @action(detail=True, methods=["get"], url_path="progress")
    def course_progress(self, request, course_id=None):
        try:
            course = Course.objects.get(id=course_id)
        except Course.DoesNotExist:
            return Response("Course not found.", status=status.HTTP_404_NOT_FOUND)

        # Students see their own progress
        if request.user.role == 'student':
            enrollment = self.get_enrollment(request.user, course)
            if not enrollment:
                return Response("You are not enrolled in this course.", status=status.HTTP_403_FORBIDDEN)
        
        # Instructors can see progress for their courses
        elif request.user.role == 'instructor':
            if course.created_by != request.user:
                return Response("You are not the instructor of this course.", status=status.HTTP_403_FORBIDDEN)
            
            # Return all enrollments progress for instructor
            enrollments = Enrollment.objects.filter(course=course)
            all_progress = []
            for enrollment in enrollments:
                progress_qs = Progress.objects.filter(enrollment=enrollment)
                all_progress.append({
                    "student": enrollment.student.email,
                    "completed_lessons": progress_qs.filter(completed=True).count(),
                    "progress": ProgressSerializer(progress_qs, many=True).data
                })
            
            return Response({
                "course_id": course.id,
                "total_lessons": course.lessons.count(),
                "students_progress": all_progress
            }, status=status.HTTP_200_OK)
        
        # Admin sees everything (handled by permission class)
        else:
            enrollment = self.get_enrollment(request.user, course)

        progress_qs = Progress.objects.filter(enrollment=enrollment)
        return Response({
            "course_id": course.id,
            "total_lessons": course.lessons.count(),
            "completed_lessons": progress_qs.filter(completed=True).count(),
            "progress": ProgressSerializer(progress_qs, many=True).data
        }, status=status.HTTP_200_OK)