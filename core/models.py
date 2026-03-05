from django.db import models
from django.utils import timezone


class SecurityAuditLead(models.Model):
    """Free Security Audit lead capture"""
    LOCATION_CHOICES = [
        ('home', 'Residence / Home'),
        ('shop', 'Retail Shop / Showroom'),
        ('office', 'Office / Corporate'),
        ('warehouse', 'Warehouse / Factory'),
        ('hospital', 'Hospital / Clinic'),
        ('school', 'School / College'),
        ('hotel', 'Hotel / Restaurant'),
        ('other', 'Other'),
    ]
    STATUS_CHOICES = [
        ('new', 'New Lead'),
        ('contacted', 'Contacted'),
        ('audit_scheduled', 'Audit Scheduled'),
        ('converted', 'Converted to Customer'),
        ('closed', 'Closed / Not Interested'),
    ]

    name = models.CharField(max_length=100, verbose_name="Full Name")
    phone = models.CharField(max_length=15, verbose_name="Phone Number")
    email = models.EmailField(blank=True, null=True, verbose_name="Email")
    location_area = models.CharField(max_length=200, verbose_name="Area / Locality in Madurai")
    property_type = models.CharField(max_length=20, choices=LOCATION_CHOICES, default='home')
    num_cameras_needed = models.CharField(max_length=50, blank=True, verbose_name="Estimated Cameras Needed")
    message = models.TextField(blank=True, verbose_name="Additional Requirements")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField(default=timezone.now)
    follow_up_date = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True, verbose_name="Admin Notes")

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Security Audit Lead"
        verbose_name_plural = "Security Audit Leads"

    def __str__(self):
        return f"{self.name} — {self.phone} ({self.get_status_display()})"


class ContactInquiry(models.Model):
    """General contact form submissions"""
    INQUIRY_TYPE = [
        ('general', 'General Inquiry'),
        ('installation', 'New Installation'),
        ('repair', 'Repair / Maintenance'),
        ('amc', 'AMC Contract'),
        ('b2b', 'Business / Bulk Order'),
        ('gps', 'GPS Tracking'),
        ('biometric', 'Biometric System'),
    ]
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField(blank=True)
    inquiry_type = models.CharField(max_length=20, choices=INQUIRY_TYPE, default='general')
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Contact Inquiry"

    def __str__(self):
        return f"{self.name} — {self.get_inquiry_type_display()}"


class Product(models.Model):
    """Products/Services catalog"""
    CATEGORY_CHOICES = [
        ('cctv', 'CCTV Cameras'),
        ('ptz', 'PTZ Cameras'),
        ('biometric', 'Biometrics'),
        ('gps', 'GPS Tracking'),
        ('video_door', 'Video Door Phones'),
        ('solar', 'Solar CCTV'),
        ('ups', 'UPS / Inverters'),
        ('accessories', 'Accessories'),
    ]
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    brand = models.CharField(max_length=100, blank=True)
    description = models.TextField()
    features = models.TextField(help_text="One feature per line")
    price_range = models.CharField(max_length=100, blank=True, help_text="e.g., ₹3,500 – ₹45,000")
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return f"{self.name} ({self.brand})"

    def get_features_list(self):
        return [f.strip() for f in self.features.split('\n') if f.strip()]


class Testimonial(models.Model):
    """Customer testimonials / Google reviews"""
    CUSTOMER_TYPE = [
        ('homeowner', 'Homeowner'),
        ('business', 'Business Owner'),
        ('institution', 'Institution'),
    ]
    customer_name = models.CharField(max_length=100)
    customer_type = models.CharField(max_length=20, choices=CUSTOMER_TYPE)
    area = models.CharField(max_length=100, blank=True, help_text="e.g., Anna Nagar, Madurai")
    rating = models.PositiveSmallIntegerField(default=5)
    review_text = models.TextField()
    is_google_review = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['-rating', '-created_at']

    def __str__(self):
        return f"{self.customer_name} — {self.rating}★"


class SiteStats(models.Model):
    """Business stats displayed on site"""
    years_experience = models.PositiveIntegerField(default=13)
    installations_done = models.PositiveIntegerField(default=5000)
    cities_served = models.PositiveIntegerField(default=1)
    google_rating = models.DecimalField(max_digits=2, decimal_places=1, default=5.0)
    response_time_hours = models.PositiveIntegerField(default=2)

    class Meta:
        verbose_name = "Site Statistics"

    def __str__(self):
        return "Site Statistics"

class PageVisit(models.Model):
    """Track every page visit"""
    page = models.CharField(max_length=200)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    referrer = models.URLField(blank=True, null=True, max_length=500)
    device = models.CharField(max_length=20, default='desktop',
        choices=[('mobile','Mobile'),('tablet','Tablet'),('desktop','Desktop')])
    visited_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['-visited_at']
        verbose_name = "Page Visit"
        verbose_name_plural = "Page Visits"

    def __str__(self):
        return f"{self.page} — {self.ip_address} — {self.visited_at.strftime('%d %b %Y %H:%M')}"