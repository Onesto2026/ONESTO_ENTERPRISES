from django import forms
from django.contrib.auth.models import User
from .models import ContactMessage
from services.models import Brand, Product
import re

def validate_password_strength(password):
    errors = []
    if len(password) < 8 or len(password) > 12:
        errors.append("Password must be exactly 8-12 characters long.")
    if not any(char.isupper() for char in password):
        errors.append("Password must contain at least one uppercase letter.")
    if not any(char.islower() for char in password):
        errors.append("Password must contain at least one lowercase letter.")
    if not any(char.isdigit() for char in password):
        errors.append("Password must contain at least one number.")
    
    special_chars = "!@#$%^&*()_+-=[]{}|;:,.<>?"
    if not any(char in special_chars for char in password):
        errors.append("Password must contain at least one special character.")
        
    if errors:
        raise forms.ValidationError(errors)
    return password

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Your Email'}),
            'subject': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Subject'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Your Message'}),
        }

class EmailAuthForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-control form-control-lg bg-light border-0 shadow-sm', 
            'placeholder': 'name@example.com'
        }),
        label="Email Address"
    )

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if email:
            return email.strip().lower()
        return email

class PasswordAuthForm(forms.Form):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control form-control-lg bg-light border-0 shadow-sm', 
            'placeholder': 'Enter Password'
        }),
        label="Password"
    )

class AdminLoginForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-control form-control-lg bg-light border-0 shadow-sm', 
            'placeholder': 'Admin Email'
        }),
        label="Email Address"
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control form-control-lg bg-light border-0 shadow-sm', 
            'placeholder': 'Password'
        }),
        label="Password"
    )

class OTPVerifyForm(forms.Form):
    otp = forms.CharField(
        max_length=6,
        widget=forms.TextInput(attrs={
            'class': 'form-control form-control-lg text-center fw-bold tracking-widest bg-light border-0 shadow-sm', 
            'placeholder': 'XXXXXX',
            'style': 'letter-spacing: 0.5em;'
        }),
        label="6-Digit OTP"
    )

class UserProfileForm(forms.ModelForm):
    first_name = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control form-control-lg bg-light border-0 shadow-sm',
            'placeholder': 'Your Full Name'
        }),
        label="Full Name"
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control form-control-lg bg-light border-0 shadow-sm',
            'placeholder': 'name@example.com'
        }),
        label="Email Address"
    )

    class Meta:
        model = User
        fields = ['first_name', 'email']

class CompleteProfileForm(forms.ModelForm):
    first_name = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control form-control-lg bg-light border-0 shadow-sm',
            'placeholder': 'Your Full Name'
        }),
        label="Full Name"
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control form-control-lg bg-light border-0 shadow-sm', 
            'placeholder': 'Create a password'
        }),
        label="Password"
    )

    class Meta:
        model = User
        fields = ['first_name']

    def clean_password(self):
        password = self.cleaned_data.get('password')
        if password:
            return validate_password_strength(password)
        return password


class ResetPasswordForm(forms.Form):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control form-control-lg bg-light border-0 shadow-sm password-field',
            'placeholder': 'New password',
            'id': 'passwordInput'
        }),
        label="New Password"
    )
    
    def clean_password(self):
        password = self.cleaned_data.get('password')
        if password:
            return validate_password_strength(password)
        return password

class BrandForm(forms.ModelForm):
    class Meta:
        model = Brand
        fields = ['name', 'description', 'image']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Brand Name'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Optional description...'}),
        }

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'brand', 'description', 'image']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Product Name'}),
            'brand': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Optional product details...'}),
        }
