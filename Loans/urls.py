# urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.loan_calculator, name='loan_calculator'),
    path('register/', views.register, name='register'),
    path('logout/', views.user_logout, name='logout'),
    path('apply/', views.apply_loan, name='apply_loan'),
    path('my-loans/', views.my_loans, name='my_loans'),
    path('admin/', views.admin_loans, name='admin_loans'),
    path('review/<int:pk>/', views.review_loan, name='review_loan'),
]