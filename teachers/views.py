from django.shortcuts import render, get_object_or_404
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from core.mixins import TeacherRequiredMixin # আমাদের তৈরি TeacherRequiredMixin ইম্পোর্ট করুন
from .models import Teacher # Teacher মডেল ইম্পোর্ট করুন

class TeacherDashboardView(LoginRequiredMixin, TeacherRequiredMixin, TemplateView):
    template_name = 'teachers/teacher_dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # বর্তমান লগইন করা শিক্ষকের তথ্য আনুন
        try:
            teacher = self.request.user.teacher
        except Teacher.DoesNotExist:
            teacher = None # যদি কোনো কারণে Teacher প্রোফাইল না থাকে

        context['teacher'] = teacher
        # এখানে শিক্ষকের অন্যান্য তথ্য যেমন: অ্যাসাইন করা ক্লাস, উপস্থিতি রেকর্ড ইত্যাদি যোগ করতে পারেন
        # উদাহরণস্বরূপ:
        # context['assigned_classes'] = teacher.assigned_classes.all() if teacher else []
        # context['student_attendance_to_mark'] = ...
        return context
