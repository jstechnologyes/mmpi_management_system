from django.urls import path
from . import views # ফাংশন-বেজড ভিউর জন্য
from .views import AdminDashboardView, UserListView, UserCreateView, UserUpdateView, UserDeleteView

urlpatterns = [
    # লগইন এবং লগআউট (ফাংশন-বেজড ভিউ)
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # অ্যাডমিন ড্যাশবোর্ড (ক্লাস-বেজড ভিউ)
    path('dashboard/', AdminDashboardView.as_view(), name='admin_dashboard'),

    # ইউজার ম্যানেজমেন্ট (ক্লাস-বেজড ভিউ)
    path('users/', UserListView.as_view(), name='user_list'),
    path('users/add/', UserCreateView.as_view(), name='add_user'),
    path('users/edit/<int:pk>/', UserUpdateView.as_view(), name='edit_user'),
    path('users/delete/<int:pk>/', UserDeleteView.as_view(), name='delete_user'),
]