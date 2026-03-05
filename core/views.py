from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Product, Testimonial, SiteStats
from .forms import SecurityAuditForm, ContactForm


def get_site_context():
    """Common context for all pages"""
    try:
        stats = SiteStats.objects.first()
    except Exception:
        stats = None
    return {'stats': stats}


def home(request):
    """Homepage view"""
    context = get_site_context()
    context.update({
        'featured_products': Product.objects.filter(is_featured=True, is_active=True)[:6],
        'testimonials': Testimonial.objects.filter(is_active=True)[:6],
        'audit_form': SecurityAuditForm(),
        'contact_form': ContactForm(),
        'page': 'home',
        # SEO
        'meta_title': 'Akshayasrri Enterprises | #1 CCTV & Security Systems Madurai | 13 Years',
        'meta_description': 'Madurai\'s most trusted CCTV & security solutions provider. 13 years of expertise. Authorized dealer for Hikvision, CP Plus, Dahua. Free Security Audit. Call 9597518124.',
        'meta_keywords': 'CCTV installation Madurai, CCTV camera Madurai, security systems Madurai, CCTV shop West Marat Street, Hikvision dealer Madurai, CP Plus dealer Madurai, biometric attendance Madurai, GPS tracking Madurai',
    })
    return render(request, 'core/home.html', context)


def about(request):
    context = get_site_context()
    context.update({
        'page': 'about',
        'meta_title': 'About Us | Akshayasrri Enterprises — 13 Years of Security Excellence',
        'meta_description': 'Learn about Akshayasrri Enterprises, Madurai\'s premier security solutions company with 13 years of trust and a 5-star Google rating.',
    })
    return render(request, 'core/about.html', context)


def products(request):
    category = request.GET.get('category', '')
    all_products = Product.objects.filter(is_active=True)
    if category:
        all_products = all_products.filter(category=category)
    context = get_site_context()
    context.update({
        'products': all_products,
        'selected_category': category,
        'page': 'products',
        'meta_title': 'CCTV Cameras & Security Products | Akshayasrri Enterprises Madurai',
        'meta_description': 'Shop Hikvision, CP Plus, Dahua CCTV cameras, PTZ cameras, biometrics, GPS tracking, video door phones in Madurai. Authorized dealer.',
    })
    return render(request, 'core/products.html', context)


def for_homes(request):
    """B2C — Homeowners section"""
    context = get_site_context()
    context.update({
        'page': 'homes',
        'testimonials': Testimonial.objects.filter(is_active=True, customer_type='homeowner')[:4],
        'meta_title': 'Home CCTV Security Madurai | Protect Your Family | Akshayasrri',
        'meta_description': 'Secure your home in Madurai with professional CCTV installation. Remote monitoring, night vision, solar-powered options. Free home security audit.',
    })
    return render(request, 'core/for_homes.html', context)


def for_business(request):
    """B2B — Business owners section"""
    context = get_site_context()
    context.update({
        'page': 'business',
        'testimonials': Testimonial.objects.filter(is_active=True, customer_type='business')[:4],
        'meta_title': 'Business CCTV Security Madurai | Staff Monitoring | Loss Prevention | Akshayasrri',
        'meta_description': 'Protect your Madurai business with enterprise CCTV, biometric attendance, GPS fleet tracking. AMC contracts available. Trusted by 500+ businesses.',
    })
    return render(request, 'core/for_business.html', context)


def security_audit(request):
    """Free Security Audit landing page"""
    if request.method == 'POST':
        form = SecurityAuditForm(request.POST)
        if form.is_valid():
            lead = form.save()
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': True, 'message': 'Thank you! We will contact you within 2 hours.'})
            messages.success(request, f'✅ Thank you, {lead.name}! Our security expert will call you within 2 hours to schedule your FREE audit.')
            return redirect('audit_thank_you')
        else:
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': False, 'errors': form.errors})
    else:
        form = SecurityAuditForm()

    context = get_site_context()
    context.update({
        'form': form,
        'page': 'audit',
        'meta_title': 'Free Security Audit Madurai | Akshayasrri Enterprises',
        'meta_description': 'Book your FREE professional security audit in Madurai. Our experts visit your property and recommend the best CCTV setup. No obligation. Call 9597518124.',
    })
    return render(request, 'core/security_audit.html', context)


def audit_thank_you(request):
    return render(request, 'core/thank_you.html', {'page': 'thankyou'})


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            inquiry = form.save()
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': True})
            messages.success(request, 'Your message has been received. We will respond shortly!')
            return redirect('contact')
        else:
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': False, 'errors': form.errors})
    else:
        form = ContactForm()

    context = get_site_context()
    context.update({
        'form': form,
        'page': 'contact',
        'meta_title': 'Contact Akshayasrri Enterprises | CCTV Madurai | 9597518124',
        'meta_description': 'Contact Madurai\'s #1 security company. Visit us at West Marat Street or Anna Nagar. Call 9597518124 for immediate support.',
    })
    return render(request, 'core/contact.html', context)
