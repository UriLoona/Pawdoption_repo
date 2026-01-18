from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class CustomUser(AbstractUser):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    age = models.IntegerField(null=True, blank=True)
    phone_number = models.CharField(max_length=28, null=True, blank=True)
    email_address = models.EmailField(max_length=100, null=True, blank=True)
    is_manager = models.BooleanField(default=False)