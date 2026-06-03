from django.urls import path
from . import views

urlpatterns = [
    path("", views.feed_view, name="feed"),
    path("tweet/create/", views.create_tweet, name="create_tweet"),
    path("tweet/<int:tweet_id>/", views.tweet_detail, name="tweet_detail"),
    path("tweet/<int:tweet_id>/delete/", views.delete_tweet, name="delete_tweet"),
    path("tweet/<int:tweet_id>/like/", views.like_tweet, name="like_tweet"),
]
