
from .views import ProgressViewSet

from rest_framework.routers import DefaultRouter
from django.urls import path


urlpatterns = [
    path('progress/<int:lesson_id>/complete/', ProgressViewSet.as_view({'post': 'complete_lesson'})),
    path('progress/<int:course_id>/progress/', ProgressViewSet.as_view({'get': 'course_progress'})),
]

