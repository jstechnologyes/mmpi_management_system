from django.urls import path
from .views import (
    FinanceDashboardView,
    FeeTypeListView, FeeTypeCreateView, FeeTypeUpdateView, FeeTypeDeleteView,
    StudentFeeListView, StudentFeeCreateView, StudentFeeUpdateView, StudentFeeDeleteView,
    ExpenseTypeListView, ExpenseTypeCreateView, ExpenseTypeUpdateView, ExpenseTypeDeleteView,
    ExpenseListView, ExpenseCreateView, ExpenseUpdateView, ExpenseDeleteView,
    SalaryPaymentListView, SalaryPaymentCreateView, SalaryPaymentUpdateView, SalaryPaymentDeleteView,
)

urlpatterns = [
    path('dashboard/', FinanceDashboardView.as_view(), name='finance_dashboard'),

    # FeeType URLs
    path('feetype/', FeeTypeListView.as_view(), name='feetype_list'),
    path('feetype/add/', FeeTypeCreateView.as_view(), name='feetype_add'),
    path('feetype/edit/<int:pk>/', FeeTypeUpdateView.as_view(), name='feetype_edit'),
    path('feetype/delete/<int:pk>/', FeeTypeDeleteView.as_view(), name='feetype_delete'),

    # StudentFee URLs
    path('studentfee/', StudentFeeListView.as_view(), name='studentfee_list'),
    path('studentfee/add/', StudentFeeCreateView.as_view(), name='studentfee_add'),
    path('studentfee/edit/<int:pk>/', StudentFeeUpdateView.as_view(), name='studentfee_edit'),
    path('studentfee/delete/<int:pk>/', StudentFeeDeleteView.as_view(), name='studentfee_delete'),

    # ExpenseType URLs
    path('expensetype/', ExpenseTypeListView.as_view(), name='expensetype_list'),
    path('expensetype/add/', ExpenseTypeCreateView.as_view(), name='expensetype_add'),
    path('expensetype/edit/<int:pk>/', ExpenseTypeUpdateView.as_view(), name='expensetype_edit'),
    path('expensetype/delete/<int:pk>/', ExpenseTypeDeleteView.as_view(), name='expensetype_delete'),

    # Expense URLs
    path('expense/', ExpenseListView.as_view(), name='expense_list'),
    path('expense/add/', ExpenseCreateView.as_view(), name='expense_add'),
    path('expense/edit/<int:pk>/', ExpenseUpdateView.as_view(), name='expense_edit'),
    path('expense/delete/<int:pk>/', ExpenseDeleteView.as_view(), name='expense_delete'),

    # SalaryPayment URLs
    path('salarypayment/', SalaryPaymentListView.as_view(), name='salarypayment_list'),
    path('salarypayment/add/', SalaryPaymentCreateView.as_view(), name='salarypayment_add'),
    path('salarypayment/edit/<int:pk>/', SalaryPaymentUpdateView.as_view(), name='salarypayment_edit'),
    path('salarypayment/delete/<int:pk>/', SalaryPaymentDeleteView.as_view(), name='salarypayment_delete'),
]