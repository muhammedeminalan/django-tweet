from django.shortcuts import render, redirect
from django.urls import reverse, reverse_lazy
from . import models
from . import forms
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.views.generic import CreateView

def listtweet(request):
    all_tweets = models.Tweet.objects.all()
    tweet_dict = {"tweets": all_tweets}
    return render(request, 'tweetapp/listtweet.html', context=tweet_dict)

@login_required(login_url='/login')
def addtweet(request):
    if request.method == "POST":
        message = request.POST.get('message') 
        if message and len(message.strip()) > 0:
            models.Tweet.objects.create(user=request.user, message=message.strip())
        return redirect(reverse('tweetapp:listtweet'))
    else:
        return render(request, 'tweetapp/addtweet.html')


@login_required(login_url='/login')
def addtweetbyform(request):
     if request.method == "POST":
         form= forms.AddTweetForm(request.POST)
         if form.is_valid():
            nickname= form.cleaned_data['nickname_input']
            message= form.cleaned_data['message_input']
            models.Tweet.objects.create(user=request.user, nickname=nickname, message=message)
            return redirect(reverse('tweetapp:listtweet'))
         else:
            print("error form : ",form.errors)
            return render(request, 'tweetapp/addtweetbyform.html', context={"form":form})

     else:
         form= forms.AddTweetForm()
         return render(request, 'tweetapp/addtweetbyform.html', context={"form":form})

class SignUpView(CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'

@login_required(login_url='/login')
def deletetweet(request, tweet_id):
    tweet = models.Tweet.objects.get(id=tweet_id)
    if tweet.user == request.user:
        tweet.delete()
    return redirect(reverse('tweetapp:listtweet'))

@login_required(login_url='/login')
def profile(request):
    user_profile, created = models.UserProfile.objects.get_or_create(user=request.user)
    user_tweets = models.Tweet.objects.filter(user=request.user)
    
    context = {
        'user_profile': user_profile,
        'user_tweets': user_tweets,
        'tweet_count': user_tweets.count(),
    }
    return render(request, 'tweetapp/profile.html', context)

@login_required(login_url='/login')
def editprofile(request):
    user_profile, created = models.UserProfile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        form = forms.UserProfileForm(request.POST, request.FILES, instance=user_profile)
        if form.is_valid():
            form.save()
            return redirect(reverse('tweetapp:profile'))
    else:
        form = forms.UserProfileForm(instance=user_profile)
    
    context = {
        'form': form,
        'user_profile': user_profile,
    }
    return render(request, 'tweetapp/editprofile.html', context)

@login_required(login_url='/login')
def like_tweet(request, tweet_id):
    tweet = models.Tweet.objects.get(id=tweet_id)
    if request.user in tweet.likes.all():
        tweet.likes.remove(request.user)
    else:
        tweet.likes.add(request.user)
    return redirect(reverse('tweetapp:listtweet'))

@login_required(login_url='/login')
def edittweet(request, tweet_id):
    tweet = models.Tweet.objects.get(id=tweet_id)
    if tweet.user != request.user:
        return redirect(reverse('tweetapp:listtweet'))
    
    if request.method == 'POST':
        form = forms.EditTweetForm(request.POST, instance=tweet)
        if form.is_valid():
            form.save()
            return redirect(reverse('tweetapp:listtweet'))
    else:
        form = forms.EditTweetForm(instance=tweet)
    
    return render(request, 'tweetapp/edittweet.html', {'form': form, 'tweet': tweet})
