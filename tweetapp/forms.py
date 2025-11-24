from django import forms
from django.contrib.auth.models import User
from .models import UserProfile, Tweet

class AddTweetForm(forms.Form):
    nickname_input = forms.CharField(max_length=50, label='Nickname')
    message_input = forms.CharField(max_length=280, label='Message',)

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['profile_picture', 'bio', 'location', 'birth_date']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Kendiniz hakkında birkaç söz...'}),
            'location': forms.TextInput(attrs={'placeholder': 'Şehir, Ülke'}),
            'birth_date': forms.DateInput(attrs={'type': 'date'}),
        }
        labels = {
            'profile_picture': 'Profil Fotoğrafı',
            'bio': 'Biyografi',
            'location': 'Konum',
            'birth_date': 'Doğum Tarihi',
        }

class EditTweetForm(forms.ModelForm):
    class Meta:
        model = Tweet
        fields = ['message']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Tweet mesajınızı yazın...'}),
        }
        labels = {
            'message': 'Mesaj',
        }
    