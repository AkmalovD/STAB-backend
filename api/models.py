from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    firebase_uid = models.CharField(max_length=128, unique=True)
    email = models.EmailField(unique=True)
    
    def __str__(self):
        return self.email

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    full_name = models.CharField(max_length=200)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    nationality = models.CharField(max_length=100, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.full_name} ({self.user.email})"

class JourneyProfile(models.Model):
    PHASE_CHOICES = [
        ('planning', 'Planning'),
        ('application', 'Application'),
        ('visa', 'Visa Process'),
        ('preparation', 'Preparation'),
        ('travel', 'Travel'),
        ('settled', 'Settled'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='journey_profiles')
    destination_country = models.CharField(max_length=100)
    destination_city = models.CharField(max_length=100, blank=True, null=True)
    intended_start_date = models.DateField()
    current_phase = models.CharField(max_length=20, choices=PHASE_CHOICES, default='planning')
    progress_percentage = models.IntegerField(default=0)
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.email} - {self.destination_country}"