from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Tweet, Comment
from .forms import TweetForm, CommentForm


@login_required
def feed_view(request):
    following_users = request.user.following.all()
    tweets = Tweet.objects.filter(author__in=following_users).order_by("-created_at")
    form = TweetForm()
    return render(request, "tweets/feed.html", {"tweets": tweets, "form": form})


@login_required
def create_tweet(request):
    if request.method == "POST":
        form = TweetForm(request.POST)
        if form.is_valid():
            tweet = form.save(commit=False)
            tweet.author = request.user
            tweet.save()
    return redirect("feed")


@login_required
def delete_tweet(request, tweet_id):
    tweet = get_object_or_404(Tweet, id=tweet_id, author=request.user)
    tweet.delete()
    return redirect("feed")


@login_required
def like_tweet(request, tweet_id):
    tweet = get_object_or_404(Tweet, id=tweet_id)
    if tweet.likes.filter(pk=request.user.pk).exists():
        tweet.likes.remove(request.user)
    else:
        tweet.likes.add(request.user)
    return redirect(request.META.get("HTTP_REFERER", "feed"))


@login_required
def tweet_detail(request, tweet_id):
    tweet = get_object_or_404(Tweet, id=tweet_id)
    comment_form = CommentForm(request.POST or None)
    if request.method == "POST" and comment_form.is_valid():
        comment = comment_form.save(commit=False)
        comment.tweet = tweet
        comment.author = request.user
        comment.save()
        return redirect("tweet_detail", tweet_id=tweet_id)
    return render(request, "tweets/tweet_detail.html", {"tweet": tweet, "comment_form": comment_form})
