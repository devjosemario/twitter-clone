from django.urls import path
from .api_views import TweetListCreateAPIView, TweetDetailAPIView, LikeTweetAPIView, CommentAPIView, FeedAPIView

urlpatterns = [
    path("tweets/", TweetListCreateAPIView.as_view(), name="api_tweets"),
    path("tweets/feed/", FeedAPIView.as_view(), name="api_feed"),
    path("tweets/<int:pk>/", TweetDetailAPIView.as_view(), name="api_tweet_detail"),
    path("tweets/<int:tweet_id>/like/", LikeTweetAPIView.as_view(), name="api_like_tweet"),
    path("tweets/<int:tweet_id>/comments/", CommentAPIView.as_view(), name="api_comments"),
]
