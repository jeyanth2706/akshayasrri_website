from django.contrib import admin
from django.utils.html import format_html
from django.urls import path
from django.shortcuts import render
from django.db.models import Count
from datetime import date, timedelta
from .models import SecurityAuditLead, ContactInquiry, Product, Testimonial, SiteStats, PageVisit


class AkshayasrriAdminSite(admin.AdminSite):
    site_header = '🛡️ Akshayasrri Enterprises — Admin'
    site_title = 'Akshayasrri Admin'
    index_title = 'Business Dashboard'

    def get_urls(self):
        urls = super().get_urls()
        custom = [
            path('dashboard/', self.admin_view(self.dashboard_view), name='dashboard'),
        ]
        return custom + urls

    def dashboard_view(self, request):
        today = date.today()
        week_ago = today - timedelta(days=7)
        month_ago = today - timedelta(days=30)
        visit_stats = {
            'today': PageVisit.objects.filter(visited_at__date=today).count(),
            'this_week': PageVisit.objects.filter(visited_at__date__gte=week_ago).count(),
            'this_month': PageVisit.objects.filter(visited_at__date__gte=month_ago).count(),
            'total': PageVisit.objects.count(),
            'top_pages': list(PageVisit.objects.values('page').annotate(count=Count('id')).order_by('-count')[:6]),
            'by_device': list(PageVisit.objects.values('device').annotate(count=Count('id')).order_by('-count')),
        }
        daily_visits = []
        for i in range(6, -1, -1):
            d = today - timedelta(days=i)
            count = PageVisit.objects.filter(visited_at__date=d).count()
            daily_visits.append({'date': d.strftime('%d %b'), 'count': count})
        lead_stats = {
            'total': SecurityAuditLead.objects.count(),
            'new': SecurityAuditLead.objects.filter(status='new').count(),
            'contacted': SecurityAuditLead.objects.filter(status='contacted').count(),
            'converted': SecurityAuditLead.objects.filter(status='converted').count(),
            'today': SecurityAuditLead.objects.filter(created_at__date=today).count(),
            'this_week': SecurityAuditLead.objects.filter(created_at__date__gte=week_ago).count(),
            'recent': SecurityAuditLead.objects.order_by('-created_at')[:5],
        }
        inquiry_stats = {
            'total': ContactInquiry.objects.count(),
            'unread': ContactInquiry.objects.filter(is_read=False).count(),
            'recent': ContactInquiry.objects.order_by('-created_at')[:5],
        }
        context = {
            **self.each_context(request),
            'title': 'Business Dashboard',
            'visit_stats': visit_stats,
            'daily_visits': daily_visits,
            'lead_stats': lead_stats,
            'inquiry_stats': inquiry_stats,
        }
        return render(request, 'admin/dashboard.html', context)

    def index(self, request, extra_context=None):
        extra_context = extra_context or {}
        today = date.today()
        extra_context['quick_stats'] = {
            'visitors_today': PageVisit.objects.filter(visited_at__date=today).count(),
            'new_leads': SecurityAuditLead.objects.filter(status='new').count(),
            'unread_inquiries': ContactInquiry.objects.filter(is_read=False).count(),
            'total_visits': PageVisit.objects.count(),
        }
        return super().index(request, extra_context)


admin_site = AkshayasrriAdminSite(name='akshayasrri_admin')


@admin.register(SecurityAuditLead, site=admin_site)
class SecurityAuditLeadAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'location_area', 'property_type', 'colored_status', 'status', 'created_at']
    list_filter = ['status', 'property_type', 'created_at']
    search_fields = ['name', 'phone', 'location_area']
    list_editable = ['status']
    readonly_fields = ['created_at']
    date_hierarchy = 'created_at'

    def colored_status(self, obj):
        colors = {'new': '#e74c3c', 'contacted': '#f39c12', 'audit_scheduled': '#3498db', 'converted': '#27ae60', 'closed': '#95a5a6'}
        color = colors.get(obj.status, '#333')
        return format_html('<span style="background:{};color:white;padding:3px 10px;border-radius:12px;font-size:0.78rem;font-weight:700;">{}</span>', color, obj.get_status_display())
    colored_status.short_description = 'Status'


@admin.register(ContactInquiry, site=admin_site)
class ContactInquiryAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'inquiry_type', 'read_badge', 'is_read', 'created_at']
    list_filter = ['inquiry_type', 'is_read', 'created_at']
    list_editable = ['is_read']
    search_fields = ['name', 'phone', 'message']

    def read_badge(self, obj):
        if obj.is_read:
            return format_html('<span style="color:#27ae60;font-weight:700;">✓ Read</span>')
        return format_html('<span style="color:#e74c3c;font-weight:700;">● Unread</span>')
    read_badge.short_description = 'Status'


@admin.register(Product, site=admin_site)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'brand', 'price_range', 'is_featured', 'is_active']
    list_filter = ['category', 'brand', 'is_featured', 'is_active']
    list_editable = ['is_featured', 'is_active']
    search_fields = ['name', 'description']


@admin.register(Testimonial, site=admin_site)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['customer_name', 'customer_type', 'area', 'star_rating', 'is_active']
    list_editable = ['is_active']
    list_filter = ['customer_type', 'rating']

    def star_rating(self, obj):
        return '⭐' * obj.rating
    star_rating.short_description = 'Rating'


@admin.register(SiteStats, site=admin_site)
class SiteStatsAdmin(admin.ModelAdmin):
    pass


@admin.register(PageVisit, site=admin_site)
class PageVisitAdmin(admin.ModelAdmin):
    list_display = ['page', 'ip_address', 'device', 'visited_at']
    list_filter = ['page', 'device', 'visited_at']
    readonly_fields = ['page', 'ip_address', 'user_agent', 'referrer', 'device', 'visited_at']
    date_hierarchy = 'visited_at'

    def has_add_permission(self, request):
        return False