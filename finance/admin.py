
from django.contrib import admin
from .models import FeeType, StudentFee, ExpenseType, Expense, SalaryPayment

admin.site.register(FeeType)
admin.site.register(StudentFee)
admin.site.register(ExpenseType)
admin.site.register(Expense)
admin.site.register(SalaryPayment)