from django.urls import path
from .views import RegisterAPIView, LogoutAPIView
from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path("refresh/", TokenRefreshView.as_view(), name="refresh"),
    path("login/", TokenObtainPairView.as_view(), name="login"),
    path('register/', RegisterAPIView.as_view(), name='register'),
    path('logout/', LogoutAPIView.as_view(), name='logout'),

]