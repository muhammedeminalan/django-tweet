from django.urls import path
from . import views
app_name = 'tweetapp'

urlpatterns = [
   path('', views.listtweet, name='listtweet'),
   path('addtweet/', views.addtweet, name='addtweet'),
   path('addtweetbyform/', views.addtweetbyform, name='addtweetbyform'),
   path('deletetweet/<int:tweet_id>/', views.deletetweet, name='deletetweet'),
   path('edittweet/<int:tweet_id>/', views.edittweet, name='edittweet'),
   path('profile/', views.profile, name='profile'),
   path('profile/edit/', views.editprofile, name='editprofile'),
   path('like/<int:tweet_id>/', views.like_tweet, name='like_tweet'),
]
