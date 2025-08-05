from django.urls import path
from .views import TeacherDashboardView

urlpatterns = [
    path('dashboard/', TeacherDashboardView.as_view(), name='teacher_dashboard'),
    # শিক্ষকের অন্যান্য মডিউলের URL গুলো এখানে যোগ করা হবে
]
