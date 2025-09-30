from django.contrib import admin
from django.conf.urls.static import static
from django.conf import settings
from django.urls import path, include
from decouple import config
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework_simplejwt.authentication import JWTAuthentication
from drf_spectacular.views import SpectacularSwaggerView,SpectacularAPIView

schema_view = get_schema_view(
    openapi.Info(
        title="LMS API",
        default_version="v1",
        description="API documentation for Learning Management System",
        license=openapi.License(name="MIT License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
    authentication_classes=[JWTAuthentication],
    urlconf='lms_project.urls',  
)

urlpatterns = [
    path("admin/", admin.site.urls),
    path('api/v1/', include([
        path('auth/', include('apps.accounts.urls')),
        path("", include("apps.courses.urls")),
        path("", include("apps.lessons.urls")),
        path("", include("apps.enrollments.urls")),
        path("", include("apps.progress.urls")),
        path("", include("apps.reviews.urls")),





    ])),
    # path('docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    # path('schema/', SpectacularAPIView.as_view(), name='schema'),
    path("swagger/", schema_view.with_ui("swagger", cache_timeout=0), name="schema-swagger-ui"),
    path("redoc/", schema_view.with_ui("redoc", cache_timeout=0), name="schema-redoc"),
 
    ]

if config("DEBUG", cast=bool, default=False):
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

admin.site.site_header = "LMS Administration"
admin.site.site_title = "LMS Admin Portal"
admin.site.index_title = "Welcome to LMS Administration"