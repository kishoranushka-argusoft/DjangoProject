from django.shortcuts import render, redirect, get_object_or_404
from .models import Tweet
from .forms import TweetForms


# Create your views here.
def home(request):
    return render(request, "index.html")


def tweet_list(request):
    tweet = Tweet.objects.all().order_by("-created_at")
    return render(request, 'tweet_list.html', {'tweet': tweet})

def tweet_create(request):
    if request.method == 'POST':
        form = TweetForms(request.POST, request.FILES)
        if form.is_valid():
            tweet = form.save(commit=False)
            tweet.user = request.user
            form.save()
            return redirect('tweet_list')
    else:
        form = TweetForms()

    return render(request, 'tweet_form.html', {'form': form})


def tweet_edit(request, tweet_id):
    tweet = get_object_or_404(Tweet, pk= tweet_id, user=request.user)
    if request.method == 'POST':
        form = TweetForms(request.POST, request.FILES, instance=tweet)
        if form.is_valid():
            tweet = form.save(commit=False)
            tweet.user = request.user
            tweet.save()
            return redirect('tweet_list')
    else:
        form = TweetForms(instance=tweet)

    return render(request, 'tweet_form.html', {'form': form})


def tweet_delete(request, tweet_id):
    tweet = get_object_or_404(Tweet, pk=tweet_id, user= request.user)
    if request.method == 'POST':
        tweet.delete()
        return redirect('tweet_list')
    
    return render(request, 'tweet_confirm_delete.html', {'tweet':tweet})