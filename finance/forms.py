from django import forms
from .models import FeeType, StudentFee, ExpenseType, Expense, SalaryPayment

class FeeTypeForm(forms.ModelForm):
    class Meta:
        model = FeeType
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'ফি-এর প্রকারের নাম'}),
            'amount': forms.NumberInput(attrs={'placeholder': 'পরিমাণ'}),
            'description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'বর্ণনা'}),
        }

class StudentFeeForm(forms.ModelForm):
    class Meta:
        model = StudentFee
        fields = '__all__'
        widgets = {
            'student': forms.Select(attrs={'class': 'block w-full'}),
            'fee_type': forms.Select(attrs={'class': 'block w-full'}),
            'amount_due': forms.NumberInput(attrs={'placeholder': 'মোট ফি'}),
            'amount_paid': forms.NumberInput(attrs={'placeholder': 'পরিশোধিত পরিমাণ'}),
            'payment_date': forms.DateInput(attrs={'type': 'date'}),
            'collected_by': forms.Select(attrs={'class': 'block w-full'}),
            'remarks': forms.Textarea(attrs={'rows': 3, 'placeholder': 'মন্তব্য'}),
        }

class ExpenseTypeForm(forms.ModelForm):
    class Meta:
        model = ExpenseType
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'খরচের প্রকারের নাম'}),
            'description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'বর্ণনা'}),
        }

class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense
        fields = '__all__'
        widgets = {
            'expense_type': forms.Select(attrs={'class': 'block w-full'}),
            'amount': forms.NumberInput(attrs={'placeholder': 'পরিমাণ'}),
            'date': forms.DateInput(attrs={'type': 'date'}),
            'description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'বিস্তারিত'}),
            'recorded_by': forms.Select(attrs={'class': 'block w-full'}),
        }

class SalaryPaymentForm(forms.ModelForm):
    class Meta:
        model = SalaryPayment
        fields = '__all__'
        widgets = {
            'teacher': forms.Select(attrs={'class': 'block w-full'}),
            'amount': forms.NumberInput(attrs={'placeholder': 'বেতন'}),
            'payment_date': forms.DateInput(attrs={'type': 'date'}),
            'month': forms.TextInput(attrs={'placeholder': 'মাস (যেমন: January)'}),
            'year': forms.NumberInput(attrs={'placeholder': 'বছর (যেমন: 2025)'}),
            'paid_by': forms.Select(attrs={'class': 'block w-full'}),
            'remarks': forms.Textarea(attrs={'rows': 3, 'placeholder': 'মন্তব্য'}),
        }
