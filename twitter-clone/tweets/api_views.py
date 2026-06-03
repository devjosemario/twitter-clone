from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import Tweet, Comment
from .serializers import TweetSerializer, CommentSerializer


class FeedAPIView(generics.ListAPIView):
    serializer_class = TweetSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        following = self.request.user.following.all()
        return Tweet.objects.filter(author__in=following).order_by("-created_at")


class TweetListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = TweetSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Tweet.objects.all()

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class TweetDetailAPIView(generics.RetrieveDestroyAPIView):
    serializer_class = TweetSerializer
    permission_classes = [IsAuthenticated]
    queryset = Tweet.objects.all()


class LikeTweetAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, tweet_id):
        tweet = get_object_or_404(Tweet, id=tweet_id)
        if tweet.likes.filter(pk=request.user.pk).exists():
            tweet.likes.remove(request.user)
            return Response({"status": "unliked", "likes_count": tweet.get_likes_count()})
        tweet.likes.add(request.user)
        return Response({"status": "liked", "likes_count": tweet.get_likes_count()})


class CommentAPIView(generics.ListCreateAPIView):
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Comment.objects.filter(tweet_id=self.kwargs["tweet_id"])

    def perform_create(self, serializer):
        tweet = get_object_or_404(Tweet, id=self.kwargs["tweet_id"])
        serializer.save(author=self.request.user, tweet=tweet)
