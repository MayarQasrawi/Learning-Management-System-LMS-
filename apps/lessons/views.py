from rest_framework import viewsets
from .models import Lesson
from .serializers import LessonSerializer
from rest_framework.parsers import MultiPartParser, FormParser,JSONParser
from django.db.models import Max
from .permissions import IsInstructorOfCourseOrEnrolledStudent


class LessonViewSet(viewsets.ModelViewSet):
    serializer_class = LessonSerializer
    parser_classes = [MultiPartParser, FormParser, JSONParser]
    permission_classes=[IsInstructorOfCourseOrEnrolledStudent]
    def get_queryset(self):
        return Lesson.objects.filter(course_id=self.kwargs.get('course__pk') or self.kwargs.get('course_pk'))

    def perform_create(self, serializer):
        course_id = self.kwargs.get('course__pk') or self.kwargs.get('course_pk')
        serializer.save(
            course_id=course_id,
            order=(Lesson.objects.filter(course_id=course_id).aggregate(Max('order'))['order__max'] or 0) + 1
        )
