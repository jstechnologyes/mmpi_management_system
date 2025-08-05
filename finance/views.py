from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.views.generic import TemplateView, ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from core.mixins import AdminRequiredMixin # অ্যাডমিন অ্যাক্সেস নিশ্চিত করতে
from django.urls import reverse_lazy
from django.db.models import Sum

from .models import FeeType, StudentFee, ExpenseType, Expense, SalaryPayment
from .forms import FeeTypeForm, StudentFeeForm, ExpenseTypeForm, ExpenseForm, SalaryPaymentForm

# ফিনান্স ড্যাশবোর্ড ভিউ
class FinanceDashboardView(LoginRequiredMixin, AdminRequiredMixin, TemplateView):
    template_name = 'finance/finance_dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        total_fees_collected = StudentFee.objects.filter(is_paid=True).aggregate(Sum('amount_paid'))['amount_paid__sum'] or 0
        total_expenses = Expense.objects.aggregate(Sum('amount'))['amount__sum'] or 0
        total_salaries_paid = SalaryPayment.objects.aggregate(Sum('amount'))['amount__sum'] or 0

        context['total_fees_collected'] = total_fees_collected
        context['total_expenses'] = total_expenses
        context['total_salaries_paid'] = total_salaries_paid
        context['net_balance'] = total_fees_collected - (total_expenses + total_salaries_paid)
        return context

# --- FeeType Views ---
class FeeTypeListView(LoginRequiredMixin, AdminRequiredMixin, ListView):
    model = FeeType
    template_name = 'finance/feetype_list.html'
    context_object_name = 'fee_types'
    ordering = ['name']

class FeeTypeCreateView(LoginRequiredMixin, AdminRequiredMixin, CreateView):
    model = FeeType
    form_class = FeeTypeForm
    template_name = 'finance/feetype_form.html'
    success_url = reverse_lazy('feetype_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'নতুন ফি-এর প্রকার যোগ করুন'
        return context

    def form_valid(self, form):
        messages.success(self.request, "ফি-এর প্রকার সফলভাবে যোগ করা হয়েছে।")
        return super().form_valid(form)

class FeeTypeUpdateView(LoginRequiredMixin, AdminRequiredMixin, UpdateView):
    model = FeeType
    form_class = FeeTypeForm
    template_name = 'finance/feetype_form.html'
    success_url = reverse_lazy('feetype_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'ফি-এর প্রকার এডিট করুন'
        return context

    def form_valid(self, form):
        messages.success(self.request, "ফি-এর প্রকার সফলভাবে আপডেট করা হয়েছে।")
        return super().form_valid(form)

class FeeTypeDeleteView(LoginRequiredMixin, AdminRequiredMixin, DeleteView):
    model = FeeType
    template_name = 'finance/feetype_confirm_delete.html'
    success_url = reverse_lazy('feetype_list')
    context_object_name = 'feetype'

    def form_valid(self, form):
        messages.success(self.request, "ফি-এর প্রকার সফলভাবে মুছে ফেলা হয়েছে।")
        return super().form_valid(form)

# --- StudentFee Views ---
class StudentFeeListView(LoginRequiredMixin, AdminRequiredMixin, ListView):
    model = StudentFee
    template_name = 'finance/studentfee_list.html'
    context_object_name = 'student_fees'
    ordering = ['-created_at']

class StudentFeeCreateView(LoginRequiredMixin, AdminRequiredMixin, CreateView):
    model = StudentFee
    form_class = StudentFeeForm
    template_name = 'finance/studentfee_form.html'
    success_url = reverse_lazy('studentfee_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'শিক্ষার্থীর ফি যোগ করুন'
        return context

    def form_valid(self, form):
        # স্বয়ংক্রিয়ভাবে collected_by সেট করুন
        form.instance.collected_by = self.request.user
        messages.success(self.request, "শিক্ষার্থীর ফি সফলভাবে যোগ করা হয়েছে।")
        return super().form_valid(form)

class StudentFeeUpdateView(LoginRequiredMixin, AdminRequiredMixin, UpdateView):
    model = StudentFee
    form_class = StudentFeeForm
    template_name = 'finance/studentfee_form.html'
    success_url = reverse_lazy('studentfee_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'শিক্ষার্থীর ফি এডিট করুন'
        return context

    def form_valid(self, form):
        messages.success(self.request, "শিক্ষার্থীর ফি সফলভাবে আপডেট করা হয়েছে।")
        return super().form_valid(form)

class StudentFeeDeleteView(LoginRequiredMixin, AdminRequiredMixin, DeleteView):
    model = StudentFee
    template_name = 'finance/studentfee_confirm_delete.html'
    success_url = reverse_lazy('studentfee_list')
    context_object_name = 'studentfee'

    def form_valid(self, form):
        messages.success(self.request, "শিক্ষার্থীর ফি সফলভাবে মুছে ফেলা হয়েছে।")
        return super().form_valid(form)

# --- ExpenseType Views ---
class ExpenseTypeListView(LoginRequiredMixin, AdminRequiredMixin, ListView):
    model = ExpenseType
    template_name = 'finance/expensetype_list.html'
    context_object_name = 'expense_types'
    ordering = ['name']

class ExpenseTypeCreateView(LoginRequiredMixin, AdminRequiredMixin, CreateView):
    model = ExpenseType
    form_class = ExpenseTypeForm
    template_name = 'finance/expensetype_form.html'
    success_url = reverse_lazy('expensetype_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'নতুন খরচের প্রকার যোগ করুন'
        return context

    def form_valid(self, form):
        messages.success(self.request, "খরচের প্রকার সফলভাবে যোগ করা হয়েছে।")
        return super().form_valid(form)

class ExpenseTypeUpdateView(LoginRequiredMixin, AdminRequiredMixin, UpdateView):
    model = ExpenseType
    form_class = ExpenseTypeForm
    template_name = 'finance/expensetype_form.html'
    success_url = reverse_lazy('expensetype_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'খরচের প্রকার এডিট করুন'
        return context

    def form_valid(self, form):
        messages.success(self.request, "খরচের প্রকার সফলভাবে আপডেট করা হয়েছে।")
        return super().form_valid(form)

class ExpenseTypeDeleteView(LoginRequiredMixin, AdminRequiredMixin, DeleteView):
    model = ExpenseType
    template_name = 'finance/expensetype_confirm_delete.html'
    success_url = reverse_lazy('expensetype_list')
    context_object_name = 'expensetype'

    def form_valid(self, form):
        messages.success(self.request, "খরচের প্রকার সফলভাবে মুছে ফেলা হয়েছে।")
        return super().form_valid(form)

# --- Expense Views ---
class ExpenseListView(LoginRequiredMixin, AdminRequiredMixin, ListView):
    model = Expense
    template_name = 'finance/expense_list.html'
    context_object_name = 'expenses'
    ordering = ['-date']

class ExpenseCreateView(LoginRequiredMixin, AdminRequiredMixin, CreateView):
    model = Expense
    form_class = ExpenseForm
    template_name = 'finance/expense_form.html'
    success_url = reverse_lazy('expense_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'নতুন খরচ যোগ করুন'
        return context

    def form_valid(self, form):
        # স্বয়ংক্রিয়ভাবে recorded_by সেট করুন
        form.instance.recorded_by = self.request.user
        messages.success(self.request, "খরচ সফলভাবে যোগ করা হয়েছে।")
        return super().form_valid(form)

class ExpenseUpdateView(LoginRequiredMixin, AdminRequiredMixin, UpdateView):
    model = Expense
    form_class = ExpenseForm
    template_name = 'finance/expense_form.html'
    success_url = reverse_lazy('expense_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'খরচ এডিট করুন'
        return context

    def form_valid(self, form):
        messages.success(self.request, "খরচ সফলভাবে আপডেট করা হয়েছে।")
        return super().form_valid(form)

class ExpenseDeleteView(LoginRequiredMixin, AdminRequiredMixin, DeleteView):
    model = Expense
    template_name = 'finance/expense_confirm_delete.html'
    success_url = reverse_lazy('expense_list')
    context_object_name = 'expense'

    def form_valid(self, form):
        messages.success(self.request, "খরচ সফলভাবে মুছে ফেলা হয়েছে।")
        return super().form_valid(form)

# --- SalaryPayment Views ---
class SalaryPaymentListView(LoginRequiredMixin, AdminRequiredMixin, ListView):
    model = SalaryPayment
    template_name = 'finance/salarypayment_list.html'
    context_object_name = 'salary_payments'
    ordering = ['-payment_date']

class SalaryPaymentCreateView(LoginRequiredMixin, AdminRequiredMixin, CreateView):
    model = SalaryPayment
    form_class = SalaryPaymentForm
    template_name = 'finance/salarypayment_form.html'
    success_url = reverse_lazy('salarypayment_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'বেতন পরিশোধ যোগ করুন'
        return context

    def form_valid(self, form):
        # স্বয়ংক্রিয়ভাবে paid_by সেট করুন
        form.instance.paid_by = self.request.user
        messages.success(self.request, "বেতন পরিশোধ সফলভাবে যোগ করা হয়েছে।")
        return super().form_valid(form)

class SalaryPaymentUpdateView(LoginRequiredMixin, AdminRequiredMixin, UpdateView):
    model = SalaryPayment
    form_class = SalaryPaymentForm
    template_name = 'finance/salarypayment_form.html'
    success_url = reverse_lazy('salarypayment_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'বেতন পরিশোধ এডিট করুন'
        return context

    def form_valid(self, form):
        messages.success(self.request, "বেতন পরিশোধ সফলভাবে আপডেট করা হয়েছে।")
        return super().form_valid(form)

class SalaryPaymentDeleteView(LoginRequiredMixin, AdminRequiredMixin, DeleteView):
    model = SalaryPayment
    template_name = 'finance/salarypayment_confirm_delete.html'
    success_url = reverse_lazy('salarypayment_list')
    context_object_name = 'salarypayment'

    def form_valid(self, form):
        messages.success(self.request, "বেতন পরিশোধ সফলভাবে মুছে ফেলা হয়েছে।")
        return super().form_valid(form)