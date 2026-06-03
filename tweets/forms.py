from django import forms
from .models import Tweet, Comment


class TweetForm(forms.ModelForm):
    class Meta:
        model = Tweet
        fields = ["content"]
        widgets = {
            "content": forms.Textarea(attrs={
                "rows": 3,
                "maxlength": 280,
                "placeholder": "O que está acontecendo?",
            }),
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["content"]
        widgets = {
            "content": forms.Textarea(attrs={
                "rows": 2,
                "maxlength": 280,
                "placeholder": "Escreva um comentário...",
            }),
        }
