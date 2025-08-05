from django.db import models
from core.models import CustomUser

class Teacher(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    teacher_id = models.CharField(max_length=20, unique=True, verbose_name="শিক্ষকের আইডি")
    department = models.CharField(max_length=100, verbose_name="ডিপার্টমেন্ট")
    qualification = models.CharField(max_length=100, verbose_name="শিক্ষাগত যোগ্যতা")
    joining_date = models.DateField(verbose_name="যোগদান তারিখ")

    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name}"