from django.db import models

class SignUp(models.Model):
    name = models.CharField(max_length=10, unique=True, blank=False)
    ministry = models.CharField(max_length=100, blank=False, unique=True)
    phone_number = models.CharField(max_length=20, blank=False, unique=True)
    email = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)
    password = models.CharField(max_length=12)
    password2 = models.CharField(max_length=12)

    def __str__(self):
        return self.name

