from rest_framework_nested import routers
from .views import EnrollmentViewSet

router = routers.DefaultRouter()
router.register(r"enrollments", EnrollmentViewSet, basename="enrollment")

urlpatterns = router.urls
