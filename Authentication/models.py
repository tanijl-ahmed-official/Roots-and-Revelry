from django.db import models

# Create your models here.
class Login(models.Model):
    username = models.CharField(max_length=30, unique=True)
    password = models.CharField(max_length=30)

    def __str__(self):
        return self.username
class Register(models.Model):
    username = models.CharField(max_length=30, unique=True)
    email = models.EmailField(max_length=30, unique=True)
    password = models.CharField(max_length=30)

    def __str__(self):
        return self.username

class ForgotPassword(models.Model):
    email = models.EmailField(max_length=30, unique=True)
    new_password = models.CharField(max_length=30)

    def __str__(self):
        return self.email