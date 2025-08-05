from django.db import models
from teachers.models import Teacher # Teacher মডেল ইম্পোর্ট করুন

class Department(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="ডিপার্টমেন্টের নাম")
    short_name = models.CharField(max_length=20, unique=True, verbose_name="সংক্ষিপ্ত নাম")
    description = models.TextField(blank=True, null=True, verbose_name="বর্ণনা")

    def __str__(self):
        return self.name

class Course(models.Model):
    name = models.CharField(max_length=200, verbose_name="কোর্স/প্রোগ্রামের নাম")
    code = models.CharField(max_length=20, unique=True, verbose_name="কোর্স কোড")
    department = models.ForeignKey(Department, on_delete=models.CASCADE, verbose_name="ডিপার্টমেন্ট")
    duration_years = models.IntegerField(default=4, verbose_name="সময়কাল (বছর)")

    def __str__(self):
        return f"{self.name} ({self.code})"

class Semester(models.Model):
    name = models.CharField(max_length=50, verbose_name="সেমিস্টার") # যেমন: 1st, 2nd, 3rd
    academic_year = models.CharField(max_length=20, verbose_name="একাডেমিক বছর") # যেমন: 2024-2025
    start_date = models.DateField(verbose_name="শুরুর তারিখ")
    end_date = models.DateField(verbose_name="শেষের তারিখ")

    def __str__(self):
        return f"{self.name} সেমিস্টার ({self.academic_year})"

class Subject(models.Model):
    name = models.CharField(max_length=200, verbose_name="সাবজেক্টের নাম")
    code = models.CharField(max_length=20, unique=True, verbose_name="সাবজেক্ট কোড")
    credit = models.DecimalField(max_digits=4, decimal_places=2, verbose_name="ক্রেডিট")
    department = models.ForeignKey(Department, on_delete=models.CASCADE, verbose_name="ডিপার্টমেন্ট")
    semester = models.ForeignKey(Semester, on_delete=models.CASCADE, verbose_name="সেমিস্টার")
    assigned_teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="অ্যাসাইন করা শিক্ষক")

    def __str__(self):
        return f"{self.name} ({self.code})"

class ClassRoutine(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, verbose_name="সাবজেক্ট")
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, verbose_name="শিক্ষক")
    semester = models.ForeignKey(Semester, on_delete=models.CASCADE, verbose_name="সেমিস্টার")
    department = models.ForeignKey(Department, on_delete=models.CASCADE, verbose_name="ডিপার্টমেন্ট")

    DAY_CHOICES = [
        ('sat', 'শনিবার'),
        ('sun', 'রবিবার'),
        ('mon', 'সোমবার'),
        ('tue', 'মঙ্গলবার'),
        ('wed', 'বুধবার'),
        ('thu', 'বৃহস্পতিবার'),
        ('fri', 'শুক্রবার'),
    ]
    day_of_week = models.CharField(max_length=3, choices=DAY_CHOICES, verbose_name="সপ্তাহের দিন")
    start_time = models.TimeField(verbose_name="শুরুর সময়")
    end_time = models.TimeField(verbose_name="শেষের সময়")
    room_no = models.CharField(max_length=50, verbose_name="রুম নম্বর")

    class Meta:
        unique_together = ('semester', 'day_of_week', 'start_time', 'room_no') # একই রুমে একই সময়ে একাধিক ক্লাস না হয়
        ordering = ['semester', 'day_of_week', 'start_time']

    def __str__(self):
        return f"{self.subject.name} - {self.get_day_of_week_display()} ({self.start_time}-{self.end_time})"


# ---------------------------------------------------------------------------------------------------
# academics/admin.py (নতুন ফাইল তৈরি করুন)
# ---------------------------------------------------------------------------------------------------
# অ্যাডমিন প্যানেলে একাডেমিক মডেলগুলো রেজিস্টার করছি।

from django.contrib import admin
from .models import Department, Course, Semester, Subject, ClassRoutine

admin.site.register(Department)
admin.site.register(Course)
admin.site.register(Semester)
admin.site.register(Subject)
admin.site.register(ClassRoutine)


# ---------------------------------------------------------------------------------------------------
# academics/forms.py (নতুন ফাইল তৈরি করুন)
# ---------------------------------------------------------------------------------------------------
# একাডেমিক মডেলগুলোর জন্য ফর্ম তৈরি করা হবে।

from django import forms
from .models import Department, Course, Semester, Subject, ClassRoutine

class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'ডিপার্টমেন্টের নাম'}),
            'short_name': forms.TextInput(attrs={'placeholder': 'সংক্ষিপ্ত নাম (যেমন: CSE)'}),
            'description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'বর্ণনা'}),
        }

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'কোর্স/প্রোগ্রামের নাম'}),
            'code': forms.TextInput(attrs={'placeholder': 'কোর্স কোড'}),
            'department': forms.Select(attrs={'class': 'block w-full'}),
            'duration_years': forms.NumberInput(attrs={'placeholder': 'সময়কাল (বছর)'}),
        }

class SemesterForm(forms.ModelForm):
    class Meta:
        model = Semester
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'সেমিস্টার (যেমন: 1st)'}),
            'academic_year': forms.TextInput(attrs={'placeholder': 'একাডেমিক বছর (যেমন: 2024-2025)'}),
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
        }

class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'সাবজেক্টের নাম'}),
            'code': forms.TextInput(attrs={'placeholder': 'সাবজেক্ট কোড'}),
            'credit': forms.NumberInput(attrs={'placeholder': 'ক্রেডিট'}),
            'department': forms.Select(attrs={'class': 'block w-full'}),
            'semester': forms.Select(attrs={'class': 'block w-full'}),
            'assigned_teacher': forms.Select(attrs={'class': 'block w-full'}),
        }

class ClassRoutineForm(forms.ModelForm):
    class Meta:
        model = ClassRoutine
        fields = '__all__'
        widgets = {
            'subject': forms.Select(attrs={'class': 'block w-full'}),
            'teacher': forms.Select(attrs={'class': 'block w-full'}),
            'semester': forms.Select(attrs={'class': 'block w-full'}),
            'department': forms.Select(attrs={'class': 'block w-full'}),
            'day_of_week': forms.Select(attrs={'class': 'block w-full'}),
            'start_time': forms.TimeInput(attrs={'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'type': 'time'}),
            'room_no': forms.TextInput(attrs={'placeholder': 'রুম নম্বর'}),
        }