from django import forms
from .models import SecurityAuditLead, ContactInquiry


class SecurityAuditForm(forms.ModelForm):
    class Meta:
        model = SecurityAuditLead
        fields = ['name', 'phone', 'email', 'location_area', 'property_type',
                  'num_cameras_needed', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Your Full Name',
                'class': 'form-input',
            }),
            'phone': forms.TextInput(attrs={
                'placeholder': 'Mobile Number',
                'class': 'form-input',
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'Email (Optional)',
                'class': 'form-input',
            }),
            'location_area': forms.TextInput(attrs={
                'placeholder': 'Your Area / Locality in Madurai',
                'class': 'form-input',
            }),
            'property_type': forms.Select(attrs={
                'class': 'form-select',
            }),
            'num_cameras_needed': forms.TextInput(attrs={
                'placeholder': 'e.g., 4 cameras, unsure',
                'class': 'form-input',
            }),
            'message': forms.Textarea(attrs={
                'placeholder': 'Any specific requirements or concerns?',
                'class': 'form-textarea',
                'rows': 3,
            }),
        }

    def clean_phone(self):
        phone = self.cleaned_data['phone']
        digits = ''.join(filter(str.isdigit, phone))
        if len(digits) < 10:
            raise forms.ValidationError("Please enter a valid 10-digit mobile number.")
        return phone


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactInquiry
        fields = ['name', 'phone', 'email', 'inquiry_type', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Your Name', 'class': 'form-input'}),
            'phone': forms.TextInput(attrs={'placeholder': 'Phone Number', 'class': 'form-input'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Email (Optional)', 'class': 'form-input'}),
            'inquiry_type': forms.Select(attrs={'class': 'form-select'}),
            'message': forms.Textarea(attrs={
                'placeholder': 'Tell us about your security needs...',
                'class': 'form-textarea',
                'rows': 4,
            }),
        }
