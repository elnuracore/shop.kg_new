from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    phone = models.CharField(max_length=20, blank=True, null=True)
    experience = models.IntegerField(default=0)
    github_link = models.URLField(blank=True, null=True)
    skills = models.TextField(blank=True, null=True)
    expected_salary = models.IntegerField(blank=True, null=True)
    education = models.CharField(max_length=100, blank=True, null=True)
    preferred_lang = models.CharField(max_length=50, blank=True, null=True)
    portfolio = models.URLField(blank=True, null=True)
    telegram = models.CharField(max_length=50, blank=True, null=True)
    about_me = models.TextField(blank=True, null=True)