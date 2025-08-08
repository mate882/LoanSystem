# views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.utils import timezone
from .models import LoanApplication
import math

from django.contrib.auth import logout
from django.contrib.auth.forms import UserCreationForm

def loan_calculator(request):
    emi = None
    total_payment = None
    total_interest = None
    
    if request.method == 'POST':
        loan_amount = float(request.POST.get('loan_amount'))
        loan_term = int(request.POST.get('loan_term'))
        interest_rate = float(request.POST.get('interest_rate'))
        
        monthly_rate = interest_rate / (12 * 100)
        num_payments = loan_term * 12
        
        if monthly_rate > 0:
            emi = loan_amount * (monthly_rate * math.pow(1 + monthly_rate, num_payments)) / (math.pow(1 + monthly_rate, num_payments) - 1)
        else:
            emi = loan_amount / num_payments
            
        total_payment = emi * num_payments
        total_interest = total_payment - loan_amount
    
    return render(request, 'loans/calculator.html', {
        'emi': emi,
        'total_payment': total_payment,
        'total_interest': total_interest
    })

@login_required
def apply_loan(request):
    if request.method == 'POST':
        loan_amount = float(request.POST.get('loan_amount'))
        loan_term = int(request.POST.get('loan_term'))
        interest_rate = float(request.POST.get('interest_rate'))
        monthly_income = float(request.POST.get('monthly_income'))
        employment_type = request.POST.get('employment_type')
        purpose = request.POST.get('purpose')
        
        monthly_rate = interest_rate / (12 * 100)
        num_payments = loan_term * 12
        
        if monthly_rate > 0:
            emi = loan_amount * (monthly_rate * math.pow(1 + monthly_rate, num_payments)) / (math.pow(1 + monthly_rate, num_payments) - 1)
        else:
            emi = loan_amount / num_payments
        
        LoanApplication.objects.create(
            user=request.user,
            loan_amount=loan_amount,
            loan_term=loan_term,
            interest_rate=interest_rate,
            emi_amount=emi,
            monthly_income=monthly_income,
            employment_type=employment_type,
            purpose=purpose
        )
        
        messages.success(request, 'Loan application submitted successfully!')
        return redirect('my_loans')
    
    return render(request, 'loans/apply.html')

@login_required
def my_loans(request):
    applications = LoanApplication.objects.filter(user=request.user).order_by('-applied_date')
    return render(request, 'loans/my_loans.html', {'applications': applications})

def is_admin(user):
    return user.is_staff

@user_passes_test(is_admin)
def admin_loans(request):
    applications = LoanApplication.objects.all().order_by('-applied_date')
    return render(request, 'loans/admin_loans.html', {'applications': applications})

@user_passes_test(is_admin)
def review_loan(request, pk):
    application = get_object_or_404(LoanApplication, pk=pk)
    
    if request.method == 'POST':
        status = request.POST.get('status')
        admin_notes = request.POST.get('admin_notes')
        
        application.status = status
        application.admin_notes = admin_notes
        application.reviewed_date = timezone.now()
        application.save()
        
        messages.success(request, 'Loan application updated successfully!')
        return redirect('admin_loans')
    
    return render(request, 'loans/review_loan.html', {'application': application})


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully! You can now log in.')
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})


def user_logout(request):
    logout(request)
    return redirect('login')
