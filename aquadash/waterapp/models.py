from django.db import models
from django.utils import timezone
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = (
        ('citizen', 'Citizen'),
        ('ngo', 'NGO'),
        ('admin', 'Admin'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)

class Donation(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.name} donated ₹{self.amount}"

class ForumPost(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)
    def __str__(self):
        return self.title

class ForumReply(models.Model):
    post = models.ForeignKey(ForumPost, on_delete=models.CASCADE, related_name='replies')
    content = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)
    def __str__(self):
        return f"Reply to {self.post.title}"

class WaterSource(models.Model):
    SOURCE_TYPES = [
        ('well', 'Well'),
        ('borewell', 'Borewell'),
        ('tanker', 'Tanker'),
        ('river', 'River'),
    ]
    latitude = models.FloatField()
    longitude = models.FloatField()
    description = models.TextField(blank=True)
    source_type = models.CharField(max_length=20, choices=SOURCE_TYPES, default='well')
    water_quality = models.CharField(max_length=100, default='Unknown')

    def __str__(self):
        return f"{self.source_type.title()} at ({self.latitude}, {self.longitude})"

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.email}"

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(blank=True, null=True)
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    role = models.CharField(max_length=50, choices=[('citizen', 'Citizen'), ('ngo', 'NGO'), ('admin', 'Admin')], default='citizen')
    # Add any other fields you want to track about the user

    def __str__(self):
        return f'{self.user.username} Profile'
