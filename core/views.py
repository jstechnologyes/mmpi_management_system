from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.urls import reverse_lazy

# ক্লাস-বেজড ভিউ ইম্পোর্ট করুন
from django.views.generic import TemplateView, ListView, CreateView, UpdateView, DeleteView

# ফর্ম এবং মডেল ইম্পোর্ট করুন
from .models import CustomUser
from .forms import CustomUserCreationForm, CustomUserChangeForm, LoginForm

# মিক্সিন ইম্পোর্ট করুন
from .mixins import AdminRequiredMixin, StudentRequiredMixin, TeacherRequiredMixin # TeacherRequiredMixin ইম্পোর্ট করা হলো
from django.contrib.auth.mixins import LoginRequiredMixin

# কাস্টম লগইন ভিউ (এটি ফাংশন-বেজড ভিউ হিসেবেই রাখা হলো)
def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"স্বাগতম, {user.first_name}!")
                if user.user_type == '1': # অ্যাডমিন
                    return redirect('admin_dashboard')
                elif user.user_type == '2': # শিক্ষক
                    return redirect('teacher_dashboard') # শিক্ষকের ড্যাশবোর্ডে রিডাইরেক্ট করা হলো
                elif user.user_type == '3': # শিক্ষার্থী
                    return redirect('student_dashboard') # শিক্ষার্থীর ড্যাশবোর্ডে রিডাইরেক্ট করা হলো
            else:
                messages.error(request, "ভুল ইউজারনেম বা পাসওয়ার্ড।")
    else:
        form = LoginForm()
    return render(request, 'core/login.html', {'form': form})

# কাস্টম লগআউট ভিউ (আগের মতোই থাকবে)
def logout_view(request):
    logout(request)
    messages.info(request, "আপনি সফলভাবে লগআউট করেছেন।")
    return redirect('login')

# অ্যাডমিন ড্যাশবোর্ড ভিউ (আগের মতোই থাকবে)
class AdminDashboardView(LoginRequiredMixin, AdminRequiredMixin, TemplateView):
    template_name = 'core/admin_dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_users'] = CustomUser.objects.count()
        context['total_students'] = CustomUser.objects.filter(user_type='3').count()
        context['total_teachers'] = CustomUser.objects.filter(user_type='2').count()
        return context

# ইউজার তালিকা ভিউ (আগের মতোই থাকবে)
class UserListView(LoginRequiredMixin, AdminRequiredMixin, ListView):
    model = CustomUser
    template_name = 'core/user_list.html'
    context_object_name = 'users'
    ordering = ['username']

# নতুন ইউজার যোগ করার ভিউ (আগের মতোই থাকবে)
class UserCreateView(LoginRequiredMixin, AdminRequiredMixin, CreateView):
    model = CustomUser
    form_class = CustomUserCreationForm
    template_name = 'core/user_form.html'
    success_url = reverse_lazy('user_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'নতুন ইউজার যোগ করুন'
        return context

    def form_valid(self, form):
        messages.success(self.request, "ইউজার সফলভাবে যোগ করা হয়েছে।")
        return super().form_valid(form)

# ইউজার এডিট করার ভিউ (আগের মতোই থাকবে)
class UserUpdateView(LoginRequiredMixin, AdminRequiredMixin, UpdateView):
    model = CustomUser
    form_class = CustomUserChangeForm
    template_name = 'core/user_form.html'
    success_url = reverse_lazy('user_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'ইউজার এডিট করুন'
        return context

    def form_valid(self, form):
        messages.success(self.request, "ইউজার সফলভাবে আপডেট করা হয়েছে।")
        return super().form_valid(form)

# ইউজার ডিলিট করার ভিউ (আগের মতোই থাকবে)
class UserDeleteView(LoginRequiredMixin, AdminRequiredMixin, DeleteView):
    model = CustomUser
    template_name = 'core/user_confirm_delete.html'
    success_url = reverse_lazy('user_list')
    context_object_name = 'user'

    def form_valid(self, form):
        messages.success(self.request, "ইউজার সফলভাবে মুছে ফেলা হয়েছে।")
        return super().form_valid(form)
