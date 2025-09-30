from rest_framework_nested import routers
from .views import CourseViewSet, CategoryViewSet
from ..lessons.views import LessonViewSet

router = routers.DefaultRouter()
router.register(r"courses", CourseViewSet, basename="course")
router.register(r"categories", CategoryViewSet, basename="category")

courses_router = routers.NestedSimpleRouter(router, "courses", lookup="course")
courses_router.register("lessons", LessonViewSet, basename="course-lessons")

urlpatterns = router.urls + courses_router.urls
