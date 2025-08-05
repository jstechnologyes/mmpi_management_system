from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    # ব্যবহারকারীর প্রকারভেদ নির্ধারণের জন্য Choices
    USER_TYPE_CHOICES = (
        ("1", "Admin"),
        ("2", "Teacher"),
        ("3", "Student"),
    )
    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES, default='3')
    profile_photo = models.ImageField(upload_to='profile_photos/', blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
