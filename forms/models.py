from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class customUser(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    account_status = models.CharField(
        max_length=20,
        choices=[('Active', 'Active'), ('Inactive', 'Inactive')],
        default='Active'
    )
