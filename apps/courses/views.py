from rest_framework import viewsets, filters
from .models import Course, Category
from .serializers import CourseSerializer, CategorySerializer
from apps.common.permissions import IsAdminOrReadOnly,IsOwnerOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Avg


class CourseViewSet(viewsets.ModelViewSet):
    serializer_class = CourseSerializer
    permission_classes = [IsOwnerOrReadOnly]
    filter_backends = [DjangoFilterBackend,filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["title", "description"]
    filterset_fields = ['category', 'level', 'created_by']
    ordering_fields = ['created_at', 'title', 'avg_rating']
    queryset = Course.objects.all().annotate(avg_rating=Avg("reviews__rating"))



    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)
        
    


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAdminOrReadOnly]
