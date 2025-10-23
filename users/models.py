from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.

class CustomerUser (AbstractUser):

    email = models.EmailField(
        unique= True,
        null= True,
        blank=True,
        verbose_name='Email'
    )

    USERNAME_FIELD = 'email'  # reste 'username' si tu veux authentifier par username

    REQUIRED_FIELDS = ['username']  # obligatoire pour createsuperuser

    def __str__ (self):
        return self.username or self.email
    
    class Meta :
        verbose_name = 'User'
        verbose_name_plural = 'Users'
        ordering = ['-id']
    
    