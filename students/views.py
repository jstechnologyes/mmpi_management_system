from django.shortcuts import render, get_object_or_404
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from core.mixins import StudentRequiredMixin # আমাদের তৈরি StudentRequiredMixin ইম্পোর্ট করুন
from .models import Student # Student মডেল ইম্পোর্ট করুন

class StudentDashboardView(LoginRequiredMixin, StudentRequiredMixin, TemplateView):
    template_name = 'students/student_dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # বর্তমান লগইন করা শিক্ষার্থীর তথ্য আনুন
        try:
            student = self.request.user.student
        except Student.DoesNotExist:
            student = None # যদি কোনো কারণে Student প্রোফাইল না থাকে

        context['student'] = student
        # এখানে শিক্ষার্থীর অন্যান্য তথ্য যেমন: কোর্স, ফলাফল, উপস্থিতি ইত্যাদি যোগ করতে পারেন
        # উদাহরণস্বরূপ:
        # context['courses'] = student.courses.all() if student else []
        # context['results'] = student.results.all() if student else []
        # context['attendance_records'] = student.attendance_records.all() if student else []
        return context