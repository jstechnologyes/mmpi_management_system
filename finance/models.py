from django.db import models
from students.models import Student # Student মডেল ইম্পোর্ট করুন
from teachers.models import Teacher # Teacher মডেল ইম্পোর্ট করুন
from core.models import CustomUser # CustomUser মডেল ইম্পোর্ট করুন

class FeeType(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="ফি-এর প্রকার")
    amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="পরিমাণ")
    description = models.TextField(blank=True, null=True, verbose_name="বর্ণনা")

    def __str__(self):
        return self.name

class StudentFee(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, verbose_name="শিক্ষার্থী")
    fee_type = models.ForeignKey(FeeType, on_delete=models.CASCADE, verbose_name="ফি-এর প্রকার")
    amount_due = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="মোট ফি")
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name="পরিশোধিত পরিমাণ")
    payment_date = models.DateField(blank=True, null=True, verbose_name="পরিশোধের তারিখ")
    is_paid = models.BooleanField(default=False, verbose_name="পরিশোধিত?")
    collected_by = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="সংগ্রহকারী")
    remarks = models.TextField(blank=True, null=True, verbose_name="মন্তব্য")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.student.user.get_full_name()} - {self.fee_type.name}"

    def save(self, *args, **kwargs):
        if self.amount_paid >= self.amount_due:
            self.is_paid = True
        else:
            self.is_paid = False
        super().save(*args, **kwargs)

class ExpenseType(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="খরচের প্রকার")
    description = models.TextField(blank=True, null=True, verbose_name="বর্ণনা")

    def __str__(self):
        return self.name

class Expense(models.Model):
    expense_type = models.ForeignKey(ExpenseType, on_delete=models.CASCADE, verbose_name="খরচের প্রকার")
    amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="পরিমাণ")
    date = models.DateField(verbose_name="তারিখ")
    description = models.TextField(blank=True, null=True, verbose_name="বিস্তারিত")
    recorded_by = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="রেকর্ডকারী")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.expense_type.name} - {self.amount} ({self.date})"

class SalaryPayment(models.Model):
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, verbose_name="শিক্ষক")
    amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="বেতন")
    payment_date = models.DateField(verbose_name="পরিশোধের তারিখ")
    month = models.CharField(max_length=20, verbose_name="মাস")
    year = models.IntegerField(verbose_name="বছর")
    paid_by = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="পরিশোধকারী")
    remarks = models.TextField(blank=True, null=True, verbose_name="মন্তব্য")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.teacher.user.get_full_name()} - {self.month}, {self.year}"