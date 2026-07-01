from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    role_choices = (
        ('DONOR', 'Donor'),
        ('RECEIVER', 'Receiver'),
        ('ADMIN', 'Admin'),
    )
    fname = models.CharField(max_length=30, blank=True, null=True)
    lname = models.CharField(max_length=30, blank=True, null=True)
    role = models.CharField(max_length=10, choices=role_choices)
    phone_number = models.CharField(max_length=10, blank=True, null=True)
    aadhar_number = models.CharField(max_length=12, unique=True, null=True)


class Donor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='donor_profile')

    blood_group_choices = (
        ('A+', 'A+'),
        ('A-', 'A-'),
        ('B+', 'B+'),
        ('B-', 'B-'),
        ('AB+', 'AB+'),
        ('AB-', 'AB-'),
        ('O+', 'O+'),
        ('O-', 'O-'),
    )
    blood_group = models.CharField(max_length=3, choices=blood_group_choices)
    address = models.TextField()
    latitude = models.FloatField(max_length=100)
    longitude = models.FloatField(max_length=100)
    travel_radius = models.IntegerField()
    availability = models.BooleanField(default=True)


class Receiver(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='receiver_profile')

    blood_group_choices = (
        ('A+', 'A+'),
        ('A-', 'A-'),
        ('B+', 'B+'),
        ('B-', 'B-'),
        ('AB+', 'AB+'),
        ('AB-', 'AB-'),
        ('O+', 'O+'),
        ('O-', 'O-'),
    )
    blood_group = models.CharField(max_length=3, choices=blood_group_choices)
    address = models.TextField()
    latitude = models.FloatField(max_length=100)
    longitude = models.FloatField(max_length=100)


