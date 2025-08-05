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