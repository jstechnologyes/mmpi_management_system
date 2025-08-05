from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import TemplateView, ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from core.mixins import AdminRequiredMixin # অ্যাডমিন অ্যাক্সেস নিশ্চিত করতে
from django.urls import reverse_lazy
from django.contrib import messages
from django.db.models import Count

from .models import Department, Course, Semester, Subject, ClassRoutine
from .forms import DepartmentForm, CourseForm, SemesterForm, SubjectForm, ClassRoutineForm

# একাডেমিক ড্যাশবোর্ড ভিউ
class AcademicDashboardView(LoginRequiredMixin, AdminRequiredMixin, TemplateView):
    template_name = 'academics/academic_dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_departments'] = Department.objects.count()
        context['total_courses'] = Course.objects.count()
        context['total_subjects'] = Subject.objects.count()
        context['total_semesters'] = Semester.objects.count()
        context['total_class_routines'] = ClassRoutine.objects.count()
        return context

# --- Department Views ---
class DepartmentListView(LoginRequiredMixin, AdminRequiredMixin, ListView):
    model = Department
    template_name = 'academics/department_list.html'
    context_object_name = 'departments'
    ordering = ['name']

class DepartmentCreateView(LoginRequiredMixin, AdminRequiredMixin, CreateView):
    model = Department
    form_class = DepartmentForm
    template_name = 'academics/department_form.html'
    success_url = reverse_lazy('department_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'নতুন ডিপার্টমেন্ট যোগ করুন'
        return context

    def form_valid(self, form):
        messages.success(self.request, "ডিপার্টমেন্ট সফলভাবে যোগ করা হয়েছে।")
        return super().form_valid(form)

class DepartmentUpdateView(LoginRequiredMixin, AdminRequiredMixin, UpdateView):
    model = Department
    form_class = DepartmentForm
    template_name = 'academics/department_form.html'
    success_url = reverse_lazy('department_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'ডিপার্টমেন্ট এডিট করুন'
        return context

    def form_valid(self, form):
        messages.success(self.request, "ডিপার্টমেন্ট সফলভাবে আপডেট করা হয়েছে।")
        return super().form_valid(form)

class DepartmentDeleteView(LoginRequiredMixin, AdminRequiredMixin, DeleteView):
    model = Department
    template_name = 'academics/department_confirm_delete.html'
    success_url = reverse_lazy('department_list')
    context_object_name = 'department'

    def form_valid(self, form):
        messages.success(self.request, "ডিপার্টমেন্ট সফলভাবে মুছে ফেলা হয়েছে।")
        return super().form_valid(form)

# --- Course Views ---
class CourseListView(LoginRequiredMixin, AdminRequiredMixin, ListView):
    model = Course
    template_name = 'academics/course_list.html'
    context_object_name = 'courses'
    ordering = ['name']

class CourseCreateView(LoginRequiredMixin, AdminRequiredMixin, CreateView):
    model = Course
    form_class = CourseForm
    template_name = 'academics/course_form.html'
    success_url = reverse_lazy('course_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'নতুন কোর্স/প্রোগ্রাম যোগ করুন'
        return context

    def form_valid(self, form):
        messages.success(self.request, "কোর্স/প্রোগ্রাম সফলভাবে যোগ করা হয়েছে।")
        return super().form_valid(form)

class CourseUpdateView(LoginRequiredMixin, AdminRequiredMixin, UpdateView):
    model = Course
    form_class = CourseForm
    template_name = 'academics/course_form.html'
    success_url = reverse_lazy('course_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'কোর্স/প্রোগ্রাম এডিট করুন'
        return context

    def form_valid(self, form):
        messages.success(self.request, "কোর্স/প্রোগ্রাম সফলভাবে আপডেট করা হয়েছে।")
        return super().form_valid(form)

class CourseDeleteView(LoginRequiredMixin, AdminRequiredMixin, DeleteView):
    model = Course
    template_name = 'academics/course_confirm_delete.html'
    success_url = reverse_lazy('course_list')
    context_object_name = 'course'

    def form_valid(self, form):
        messages.success(self.request, "কোর্স/প্রোগ্রাম সফলভাবে মুছে ফেলা হয়েছে।")
        return super().form_valid(form)

# --- Semester Views ---
class SemesterListView(LoginRequiredMixin, AdminRequiredMixin, ListView):
    model = Semester
    template_name = 'academics/semester_list.html'
    context_object_name = 'semesters'
    ordering = ['academic_year', 'name']

class SemesterCreateView(LoginRequiredMixin, AdminRequiredMixin, CreateView):
    model = Semester
    form_class = SemesterForm
    template_name = 'academics/semester_form.html'
    success_url = reverse_lazy('semester_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'নতুন সেমিস্টার যোগ করুন'
        return context

    def form_valid(self, form):
        messages.success(self.request, "সেমিস্টার সফলভাবে যোগ করা হয়েছে।")
        return super().form_valid(form)

class SemesterUpdateView(LoginRequiredMixin, AdminRequiredMixin, UpdateView):
    model = Semester
    form_class = SemesterForm
    template_name = 'academics/semester_form.html'
    success_url = reverse_lazy('semester_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'সেমিস্টার এডিট করুন'
        return context

    def form_valid(self, form):
        messages.success(self.request, "সেমিস্টার সফলভাবে আপডেট করা হয়েছে।")
        return super().form_valid(form)

class SemesterDeleteView(LoginRequiredMixin, AdminRequiredMixin, DeleteView):
    model = Semester
    template_name = 'academics/semester_confirm_delete.html'
    success_url = reverse_lazy('semester_list')
    context_object_name = 'semester'

    def form_valid(self, form):
        messages.success(self.request, "সেমিস্টার সফলভাবে মুছে ফেলা হয়েছে।")
        return super().form_valid(form)

# --- Subject Views ---
class SubjectListView(LoginRequiredMixin, AdminRequiredMixin, ListView):
    model = Subject
    template_name = 'academics/subject_list.html'
    context_object_name = 'subjects'
    ordering = ['name']

class SubjectCreateView(LoginRequiredMixin, AdminRequiredMixin, CreateView):
    model = Subject
    form_class = SubjectForm
    template_name = 'academics/subject_form.html'
    success_url = reverse_lazy('subject_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'নতুন সাবজেক্ট যোগ করুন'
        return context

    def form_valid(self, form):
        messages.success(self.request, "সাবজেক্ট সফলভাবে যোগ করা হয়েছে।")
        return super().form_valid(form)

class SubjectUpdateView(LoginRequiredMixin, AdminRequiredMixin, UpdateView):
    model = Subject
    form_class = SubjectForm
    template_name = 'academics/subject_form.html'
    success_url = reverse_lazy('subject_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'সাবজেক্ট এডিট করুন'
        return context

    def form_valid(self, form):
        messages.success(self.request, "সাবজেক্ট সফলভাবে আপডেট করা হয়েছে।")
        return super().form_valid(form)

class SubjectDeleteView(LoginRequiredMixin, AdminRequiredMixin, DeleteView):
    model = Subject
    template_name = 'academics/subject_confirm_delete.html'
    success_url = reverse_lazy('subject_list')
    context_object_name = 'subject'

    def form_valid(self, form):
        messages.success(self.request, "সাবজেক্ট সফলভাবে মুছে ফেলা হয়েছে।")
        return super().form_valid(form)

# --- ClassRoutine Views ---
class ClassRoutineListView(LoginRequiredMixin, AdminRequiredMixin, ListView):
    model = ClassRoutine
    template_name = 'academics/classroutine_list.html'
    context_object_name = 'class_routines'
    ordering = ['semester__academic_year', 'semester__name', 'day_of_week', 'start_time']

class ClassRoutineCreateView(LoginRequiredMixin, AdminRequiredMixin, CreateView):
    model = ClassRoutine
    form_class = ClassRoutineForm
    template_name = 'academics/classroutine_form.html'
    success_url = reverse_lazy('classroutine_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'নতুন ক্লাস রুটিন যোগ করুন'
        return context

    def form_valid(self, form):
        messages.success(self.request, "ক্লাস রুটিন সফলভাবে যোগ করা হয়েছে।")
        return super().form_valid(form)

class ClassRoutineUpdateView(LoginRequiredMixin, AdminRequiredMixin, UpdateView):
    model = ClassRoutine
    form_class = ClassRoutineForm
    template_name = 'academics/classroutine_form.html'
    success_url = reverse_lazy('classroutine_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'ক্লাস রুটিন এডিট করুন'
        return context

    def form_valid(self, form):
        messages.success(self.request, "ক্লাস রুটিন সফলভাবে আপডেট করা হয়েছে।")
        return super().form_valid(form)

class ClassRoutineDeleteView(LoginRequiredMixin, AdminRequiredMixin, DeleteView):
    model = ClassRoutine
    template_name = 'academics/classroutine_confirm_delete.html'
    success_url = reverse_lazy('classroutine_list')
    context_object_name = 'class_routine'

    def form_valid(self, form):
        messages.success(self.request, "ক্লাস রুটিন সফলভাবে মুছে ফেলা হয়েছে।")
        return super().form_valid(form)
