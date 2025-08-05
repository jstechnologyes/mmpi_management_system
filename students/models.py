from django.db import models
from core.models import CustomUser

class Student(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    student_id = models.CharField(max_length=20, unique=True, verbose_name="শিক্ষার্থীর আইডি")
    department = models.CharField(max_length=100, verbose_name="ডিপার্টমেন্ট")
    session = models.CharField(max_length=50, verbose_name="সেশন")
    registration_no = models.CharField(max_length=20, unique=True, verbose_name="রেজিস্ট্রেশন নম্বর")
    phone_number = models.CharField(max_length=15, blank=True, null=True, verbose_name="ফোন নম্বর")
    address = models.TextField(verbose_name="ঠিকানা")

    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name}"