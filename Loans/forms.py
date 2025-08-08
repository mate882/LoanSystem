# forms.py
from django import forms
from .models import LoanApplication

class LoanCalculatorForm(forms.Form):
    loan_amount = forms.DecimalField(
        max_digits=12, 
        decimal_places=2,
        widget=forms.NumberInput(attrs={'step': '0.01', 'min': '1000'})
    )
    loan_term = forms.IntegerField(
        widget=forms.NumberInput(attrs={'min': '1', 'max': '30'})
    )
    interest_rate = forms.DecimalField(
        max_digits=5,
        decimal_places=2,
        widget=forms.NumberInput(attrs={'step': '0.01', 'min': '0.1'})
    )

class LoanApplicationForm(forms.ModelForm):
    class Meta:
        model = LoanApplication
        fields = [
            'loan_amount', 'loan_term', 'interest_rate', 
            'monthly_income', 'employment_type', 'purpose'
        ]
        widgets = {
            'loan_amount': forms.NumberInput(attrs={'step': '0.01', 'min': '1000'}),
            'loan_term': forms.NumberInput(attrs={'min': '1', 'max': '30'}),
            'interest_rate': forms.NumberInput(attrs={'step': '0.01', 'min': '0.1'}),
            'monthly_income': forms.NumberInput(attrs={'step': '0.01', 'min': '0'}),
            'employment_type': forms.Select(choices=[
                ('', 'Select Employment'),
                ('full-time', 'Full Time Employee'),
                ('part-time', 'Part Time Employee'),
                ('self-employed', 'Self Employed'),
                ('freelancer', 'Freelancer'),
                ('retired', 'Retired'),
                ('student', 'Student'),
            ]),
            'purpose': forms.Select(choices=[
                ('', 'Select Purpose'),
                ('home', 'Home Purchase'),
                ('car', 'Car Purchase'),
                ('personal', 'Personal Use'),
                ('business', 'Business'),
                ('education', 'Education'),
                ('medical', 'Medical'),
            ])
        }