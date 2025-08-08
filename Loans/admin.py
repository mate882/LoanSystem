# admin.py
from django.contrib import admin
from .models import LoanApplication

@admin.register(LoanApplication)
class LoanApplicationAdmin(admin.ModelAdmin):
    list_display = ['user', 'loan_amount', 'loan_term', 'status', 'applied_date']
    list_filter = ['status', 'applied_date', 'employment_type']
    search_fields = ['user__username', 'user__email']
    readonly_fields = ['applied_date', 'emi_amount']