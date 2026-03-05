from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('products/', views.products, name='products'),
    path('for-homes/', views.for_homes, name='for_homes'),
    path('for-business/', views.for_business, name='for_business'),
    path('free-security-audit/', views.security_audit, name='security_audit'),
    path('free-security-audit/thank-you/', views.audit_thank_you, name='audit_thank_you'),
    path('contact/', views.contact, name='contact'),
]
