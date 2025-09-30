from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import RegisterView, UserDetailView, ProfileView, LogoutView,MyTokenObtainPairView,AdminCreateUserView


urlpatterns = [
    path("register", RegisterView.as_view(), name="register"),
    path('register/admin/', AdminCreateUserView.as_view(), name='admin-create'),
    path("login", MyTokenObtainPairView.as_view(), name="login"),
    path("logout", LogoutView.as_view(), name="logout"),
    path("token/refresh", TokenRefreshView.as_view(), name="token_refresh"),
    path("me", UserDetailView.as_view(), name="user-detail"),
    path("profile", ProfileView.as_view(), name="profile"),
]
