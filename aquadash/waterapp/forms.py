from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Donation, ForumPost, ForumReply, WaterSource

class CitizenSignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = 'citizen'
        if commit:
            user.save()
        return user

class NGOSignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = 'ngo'
        if commit:
            user.save()
        return user

class DonationForm(forms.ModelForm):
    class Meta:
        model = Donation
        fields = '__all__'

class ForumPostForm(forms.ModelForm):
    class Meta:
        model = ForumPost
        fields = ['title', 'content']

class ForumReplyForm(forms.ModelForm):
    class Meta:
        model = ForumReply
        fields = ['content']

class WaterSourceForm(forms.ModelForm):
    class Meta:
        model = WaterSource
        fields = ['latitude', 'longitude', 'description', 'source_type', 'water_quality']
