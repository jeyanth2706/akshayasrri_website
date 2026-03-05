# 🛡️ Akshayasrri Enterprises — Django Website

**Madurai's #1 CCTV & Security Systems Company**  
Complete Django + MySQL website with lead generation, B2B/B2C pages, SEO, and admin dashboard.

---

## 📁 Project Structure

```
akshayasrri/
├── akshayasrri/          # Django project settings
│   ├── settings.py       # MySQL, email, static files config
│   ├── urls.py           # Root URL routing
│   └── wsgi.py
├── core/                 # Main app
│   ├── models.py         # SecurityAuditLead, Product, Testimonial, ContactInquiry
│   ├── views.py          # All page views
│   ├── forms.py          # Audit & Contact forms
│   ├── admin.py          # Admin panel configuration
│   ├── urls.py           # App URL patterns
│   ├── templates/core/   # All HTML templates
│   │   ├── base.html           # Navbar, footer, design system
│   │   ├── home.html           # Homepage with hero, split B2B/B2C, testimonials
│   │   ├── security_audit.html # Lead capture landing page
│   │   ├── for_homes.html      # B2C homeowners page
│   │   ├── for_business.html   # B2B business owners page
│   │   ├── products.html       # Product catalog
│   │   ├── about.html          # About + timeline
│   │   ├── contact.html        # Contact form + locations
│   │   └── thank_you.html      # Post-audit confirmation
│   ├── fixtures/
│   │   └── initial_data.json   # Sample products & testimonials
│   └── static/                 # CSS/JS/Images
├── manage.py
├── requirements.txt
├── setup_database.sql    # MySQL setup script
└── README.md
```

---

## ⚡ Quick Setup (Step by Step)

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Setup MySQL Database

```bash
mysql -u root -p < setup_database.sql
```

Then update `akshayasrri/settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'akshayasrri_db',
        'USER': 'akshayasrri_user',   # ← your MySQL user
        'PASSWORD': 'yourpassword',    # ← your MySQL password
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### 3. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Load Sample Data

```bash
python manage.py loaddata core/fixtures/initial_data.json
```

### 5. Create Admin Account

```bash
python manage.py createsuperuser
```

### 6. Run Development Server

```bash
python manage.py runserver
```

Visit: **http://127.0.0.1:8000**  
Admin: **http://127.0.0.1:8000/admin**

---

## 🌐 Website Pages

| URL | Page |
|-----|------|
| `/` | Homepage — Hero, B2B/B2C, Testimonials |
| `/free-security-audit/` | Lead Capture Landing Page ⭐ |
| `/for-homes/` | B2C Homeowners Section |
| `/for-business/` | B2B Business Owners Section |
| `/products/` | Product Catalog |
| `/about/` | About + Company Timeline |
| `/contact/` | Contact Form + Locations |
| `/admin/` | Admin Dashboard |

---

## 🎯 SEO Keywords Implemented

- CCTV installation Madurai
- CCTV camera Madurai
- Security systems Madurai
- CCTV shop West Marat Street
- Hikvision dealer Madurai
- CP Plus dealer Madurai
- Biometric attendance Madurai
- GPS tracking Madurai
- CCTV Anna Nagar Madurai
- Solar CCTV Madurai

---

## 🎨 Design System

| Token | Value | Usage |
|-------|-------|-------|
| `--blue-deep` | `#0a1628` | Backgrounds |
| `--blue-brand` | `#0e4d92` | Primary blue |
| `--gold` | `#d4a017` | Trust Gold (CTAs, accents) |
| `--silver` | `#c8d4e0` | Tech Silver (text on dark) |

**Fonts:** Barlow Condensed (headings) + Barlow (body) + Rajdhani (labels)

---

## 📊 Admin Features

- **Lead Management** — View, filter, and update audit leads with status tracking
- **Contact Inquiries** — Mark as read/unread, filter by type
- **Product Catalog** — Add/edit products, mark as featured
- **Testimonials** — Manage customer reviews
- **Site Stats** — Update counters shown on the website

---

## 📞 Business Info

- **Phone:** 9597518124
- **Locations:** West Marat Street & Anna Nagar, Madurai
- **Brands:** Hikvision · CP Plus · Dahua
- **Google Rating:** ⭐⭐⭐⭐⭐ 5.0
- **Experience:** 13+ Years

---

## 🚀 Production Deployment

1. Set `DEBUG = False` in settings.py
2. Update `ALLOWED_HOSTS` with your domain
3. Configure email settings (Gmail SMTP)
4. Run `python manage.py collectstatic`
5. Use **Gunicorn** + **Nginx** for production
6. Consider **AWS/DigitalOcean** or local hosting

```bash
# Production server
gunicorn akshayasrri.wsgi:application --bind 0.0.0.0:8000
```
