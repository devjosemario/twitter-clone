from django.urls import path
from .api_views import RegisterAPIView, LoginAPIView, ProfileAPIView, FollowAPIView

urlpatterns = [
    path("auth/register/", RegisterAPIView.as_view(), name="api_register"),
    path("auth/login/", LoginAPIView.as_view(), name="api_login"),
    path("users/<str:username>/", ProfileAPIView.as_view(), name="api_profile"),
    path("users/<str:username>/follow/", FollowAPIView.as_view(), name="api_follow"),
]
