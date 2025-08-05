from django.urls import path
from .views import StudentDashboardView

urlpatterns = [
    path('dashboard/', StudentDashboardView.as_view(), name='student_dashboard'),
    # শিক্ষার্থীর অন্যান্য মডিউলের URL গুলো এখানে যোগ করা হবে
]