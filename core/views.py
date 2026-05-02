from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.conf import settings
import threading
from .forms import (ContactForm, EmailAuthForm, PasswordAuthForm, 
                    OTPVerifyForm, UserProfileForm, CompleteProfileForm, 
                    ResetPasswordForm, AdminLoginForm, BrandForm, ProductForm)
from .models import ContactMessage,OTPRequest
from services.models import Brand, Product
from . import admin_auth

import datetime

def send_email_async(subject, message, recipient_list, html_message=None):
    """Helper to send emails in the background so it doesn't block the UI redirect."""
    def _send():
        try:
            send_mail(
                subject,
                message,
                settings.EMAIL_HOST_USER, 
                recipient_list, 
                fail_silently=False,
                html_message=html_message
            )
        except Exception as e:
            print(f"Async email error for {recipient_list}: {e}")
            
    thread = threading.Thread(target=_send)
    thread.start()

def get_otp_email_content(otp_code, context_msg):
    html_message = f"""
    <div style="font-family: 'Segoe UI', Arial, sans-serif; max-width: 600px; margin: 0 auto; border: 1px solid #e9ecef; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 12px rgba(0,0,0,0.05);">
        <div style="background-color: #0a0e17; padding: 30px; text-align: center;">
            <h1 style="color: #ffffff; margin: 0; font-size: 24px; letter-spacing: 1px;">ONESTO <span style="color: #0dcaf0;">ENTERPRISES</span></h1>
        </div>
        <div style="padding: 40px 30px; background-color: #ffffff;">
            <h2 style="color: #0f172a; margin-top: 0; font-size: 20px;">Verification Code</h2>
            <p style="color: #475569; line-height: 1.6; font-size: 16px;">
                {context_msg}
            </p>
            <div style="background-color: #f8f9fa; border: 1px dashed #ced4da; border-radius: 8px; padding: 20px; text-align: center; margin: 30px 0;">
                <span style="font-family: monospace; font-size: 36px; font-weight: bold; color: #0d6efd; letter-spacing: 8px;">{otp_code}</span>
            </div>
            <p style="color: #475569; line-height: 1.6; font-size: 16px;">
                This code is valid for exactly <strong>10 minutes</strong>. For your security, please do not share this code with anyone.
            </p>
            <hr style="border: none; border-top: 1px solid #e9ecef; margin: 30px 0;">
            <p style="color: #64748b; font-size: 14px; margin-bottom: 0; line-height: 1.6;">
                <strong>About Us:</strong> Onesto Enterprises is an export and import company based in Kerala, working at the intersection of quality sourcing and dependable global trade. From supplier selection to final delivery, we prioritize clarity, reliability, and long-term value over short-term transactions.
            </p>
        </div>
        <div style="background-color: #f8f9fa; padding: 20px; text-align: center; border-top: 1px solid #e9ecef;">
            <p style="color: #64748b; font-size: 12px; margin: 0;">
                &copy; {datetime.datetime.now().year} Onesto Enterprises. All rights reserved.<br>
                4/78B, 1ST FLOOR, UNITED TOWER, MARKET ROAD, RANDATHANI-676510
            </p>
        </div>
    </div>
    """
    
    text_message = f"""
ONESTO ENTERPRISES
-------------------

{context_msg}

Your verification code is: {otp_code}

This code is valid for exactly 10 minutes. For your security, please do not share this code with anyone.

--
About Us: Onesto Enterprises is an export and import company based in Kerala, working at the intersection of quality sourcing and dependable global trade. From supplier selection to final delivery, we prioritize clarity, reliability, and long-term value over short-term transactions.

© {datetime.datetime.now().year} Onesto Enterprises. All rights reserved.
4/78B, 1ST FLOOR, UNITED TOWER, MARKET ROAD, RANDATHANI-676510
"""
    return text_message, html_message

def home(request):
    if request.session.get('is_custom_admin'):
        return redirect('core:admin_dashboard')
        
    # Fetch 3 random brands for the homepage network showcase
    random_brands = Brand.objects.order_by('?')[:3]
    return render(request, 'core/index.html', {'random_brands': random_brands})

def about(request):
    return render(request, 'core/about.html')

def contact(request):
    if request.method == 'POST':
        if not request.user.is_authenticated:
            messages.warning(request, "Please log in to send us a message.")
            return redirect('core:login')

        form = ContactForm(request.POST)
        if form.is_valid():
            contact_msg = form.save(commit=False)
            contact_msg.name = request.user.first_name or request.user.username.split('@')[0]
            contact_msg.email = request.user.email
            contact_msg.save()
            messages.success(request, 'Your message has been sent successfully!')
            return redirect('core:contact')
    else:
        initial_data = {}
        if request.user.is_authenticated:
            initial_data['name'] = request.user.first_name or request.user.username.split('@')[0]
            initial_data['email'] = request.user.email
        form = ContactForm(initial=initial_data)
        
    return render(request, 'core/contact.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('core:home')
    
    # Clean up previous auth flows
    if request.method == 'GET' and 'is_password_reset' in request.session:
        del request.session['is_password_reset']
        
    if request.method == 'POST':
        form = EmailAuthForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('email')
            request.session['auth_email'] = email
            
            # Check if user exists OR if it's the admin email (case-insensitive)
            user_qs = User.objects.filter(email__iexact=email)
            if user_qs.exists():
                user = user_qs.first()
                if not user.is_active:
                    request.session['is_reactivation'] = True
                    otp_req, created = OTPRequest.objects.get_or_create(email=email)
                    otp_code = otp_req.generate_otp()
                    text_msg, html_msg = get_otp_email_content(otp_code, "You requested to reactivate your deactivated account. Please use the verification code below to confirm this action.")
                    send_email_async('Reactivate Your Onesto Enterprises Account', text_msg, [email], html_message=html_msg)
                    messages.warning(request, f"Your account is deactivated. We've sent an OTP to {email} to reactivate it.")
                    return redirect('core:verify_otp')
                else:
                    return redirect('core:login_password')
            elif email.lower() == settings.ADMIN_EMAIL.lower():
                return redirect('core:login_password')
            else:
                # Send OTP for signup
                otp_req, created = OTPRequest.objects.get_or_create(email=email)
                otp_code = otp_req.generate_otp()
                
                # Always print to console for development/demo safety
                print(f"OTP for {email} is {otp_code}")
                
                text_msg, html_msg = get_otp_email_content(otp_code, "Welcome! You recently initiated the signup process. Please use the verification code below to complete your registration.")
                send_email_async('Your Signup Code for Onesto Enterprises', text_msg, [email], html_message=html_msg)
                messages.success(request, f"Welcome! We've sent an OTP to {email}.")
                return redirect('core:verify_otp')
    else:
        form = EmailAuthForm()
        
    return render(request, 'core/login.html', {'form': form})

def login_password_view(request):
    if request.user.is_authenticated:
        return redirect('core:home')
        
    email = request.session.get('auth_email')
    if not email:
        return redirect('core:login')

    if request.method == 'POST':
        form = PasswordAuthForm(request.POST)
        if form.is_valid():
            password = form.cleaned_data.get('password')
            
            # Check if it's the custom admin
            if email == settings.ADMIN_EMAIL:
                if admin_auth.check_admin_password(password):
                    # Set custom admin session and clear standard auth
                    request.session['is_custom_admin'] = True
                    if 'auth_email' in request.session:
                        del request.session['auth_email']
                    # Clear any accidentally set standard login
                    if request.user.is_authenticated:
                        logout(request)
                    messages.success(request, "Welcome to the Admin Dashboard.")
                    return redirect('core:admin_dashboard')
                else:
                    messages.error(request, "Invalid admin password.")
            else:
                user = authenticate(request, username=email, password=password)
                if user is not None:
                    login(request, user)
                    if 'auth_email' in request.session:
                        del request.session['auth_email']
                    messages.success(request, f"Welcome back, {user.first_name or user.username.split('@')[0]}!")
                    return redirect('core:home')
                else:
                    messages.error(request, "Invalid password.")
    else:
        form = PasswordAuthForm()
        
    return render(request, 'core/login_password.html', {'form': form, 'email': email})

def verify_otp(request):
    if request.user.is_authenticated:
        return redirect('core:home')
        
    email = request.session.get('auth_email')
    if not email:
        return redirect('core:login')
        
    # Check if this is a password reset flow
    is_reset = request.session.get('is_password_reset', False)
    is_reactivation = request.session.get('is_reactivation', False)

    if request.method == 'POST':
        form = OTPVerifyForm(request.POST)
        if form.is_valid():
            submitted_otp = form.cleaned_data.get('otp')
            try:
                otp_req = OTPRequest.objects.get(email=email)
                if otp_req.otp_code == submitted_otp and otp_req.is_valid():
                    otp_req.delete()
                    
                    if is_reactivation:
                        user = User.objects.get(email__iexact=email)
                        user.is_active = True
                        user.save()
                        login(request, user)
                        if 'is_reactivation' in request.session:
                            del request.session['is_reactivation']
                        if 'auth_email' in request.session:
                            del request.session['auth_email']
                        messages.success(request, "Your account has been successfully reactivated! Welcome back.")
                        return redirect('core:home')
                    elif is_reset:
                        return redirect('core:reset_password')
                    else:
                        return redirect('core:complete_profile')
                else:
                    messages.error(request, "Invalid or expired OTP.")
            except OTPRequest.DoesNotExist:
                messages.error(request, "Flow expired. Please request a new OTP.")
                if is_reset:
                    return redirect('core:forgot_password')
                return redirect('core:login')
    else:
        form = OTPVerifyForm()

    return render(request, 'core/verify_otp.html', {'form': form, 'email': email, 'is_reset': is_reset})

def complete_profile_view(request):
    if request.user.is_authenticated:
        return redirect('core:home')
        
    email = request.session.get('auth_email')
    # If not in flow, redirect
    if not email or request.session.get('is_password_reset', False):
         return redirect('core:login')

    if request.method == 'POST':
        form = CompleteProfileForm(request.POST)
        if form.is_valid():
            first_name = form.cleaned_data.get('first_name')
            password = form.cleaned_data.get('password')
            
            user = User.objects.create_user(username=email, email=email, password=password, first_name=first_name)
            login(request, user)
            
            if 'auth_email' in request.session:
                del request.session['auth_email']
                
            messages.success(request, f"Welcome, {first_name}!")
            return redirect('core:home')
    else:
        form = CompleteProfileForm()
        
    return render(request, 'core/complete_profile.html', {'form': form, 'email': email})

def forgot_password_view(request):
    if request.method == 'POST':
        form = EmailAuthForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('email')
            if User.objects.filter(email__iexact=email).exists() or email.lower() == settings.ADMIN_EMAIL.lower():
                request.session['auth_email'] = email
                request.session['is_password_reset'] = True
                
                otp_req, created = OTPRequest.objects.get_or_create(email=email)
                otp_code = otp_req.generate_otp()
                
                print(f"OTP for {email} is {otp_code}")
                
                text_msg, html_msg = get_otp_email_content(otp_code, "We received a request to reset the password associated with your account. Please use the verification code below to authorize this reset.")
                send_email_async('Your Password Reset Code', text_msg, [email], html_message=html_msg)
                messages.success(request, f"A password reset OTP has been sent to {email}.")
                return redirect('core:verify_otp')
            else:
                messages.error(request, "No account found with that email address.")
    else:
        form = EmailAuthForm()
        
    return render(request, 'core/forgot_password.html', {'form': form})

from django.views.decorators.http import require_POST

@require_POST
def forgot_password_seamless_view(request):
    """
    Seamless trigger for Forgot Password from the password entry page.
    Utilizes the existing auth_email in the session to skip email entry.
    """
    email = request.session.get('auth_email')
    if not email:
        return redirect('core:login')
        
    # Check if user exists (or if it is the admin email)
    if User.objects.filter(email__iexact=email).exists() or email.lower() == settings.ADMIN_EMAIL.lower():
        request.session['is_password_reset'] = True
        
        otp_req, created = OTPRequest.objects.get_or_create(email=email)
        otp_code = otp_req.generate_otp()
        
        print(f"Seamless Forgot Password OTP for {email} is {otp_code}")
        
        text_msg, html_msg = get_otp_email_content(otp_code, "We received a request to reset the password associated with your account. Please use the verification code below to authorize this reset.")
        send_email_async('Your Password Reset Code', text_msg, [email], html_message=html_msg)
        messages.success(request, f"A password reset OTP has been sent to {email}.")
        return redirect('core:verify_otp')
    else:
        messages.error(request, "Session invalid. Please start over.")
        return redirect('core:login')

def reset_password_view(request):
    email = request.session.get('auth_email')
    is_reset = request.session.get('is_password_reset', False)
    
    if not email or not is_reset:
        return redirect('core:login')

    if request.method == 'POST':
        form = ResetPasswordForm(request.POST)
        if form.is_valid():
            password = form.cleaned_data.get('password')
            
            if email == settings.ADMIN_EMAIL:
                # Custom Admin File-Based Password Reset
                admin_auth.set_admin_password(password)
                request.session['is_custom_admin'] = True
                success_msg = "Admin password updated successfully. You are now logged in."
                redirect_target = 'core:admin_dashboard'
            else:
                # Standard User DB Password Reset
                user = User.objects.get(email=email)
                user.set_password(password)
                user.save()
                login(request, user)
                success_msg = "Your password has been reset securely. You are now logged in."
                redirect_target = 'core:home'
            
            # Clean up
            if 'auth_email' in request.session:
                del request.session['auth_email']
            if 'is_password_reset' in request.session:
                del request.session['is_password_reset']
            
            messages.success(request, success_msg)
            return redirect(redirect_target)
    else:
        form = ResetPasswordForm()
        
    return render(request, 'core/reset_password.html', {'form': form, 'email': email})

def admin_login_view(request):
    """
    Standard login form tailored to look like an admin page, 
    but utilizing the new json-file custom auth.
    """
    if request.session.get('is_custom_admin'):
        return redirect('core:admin_dashboard')
        
    if request.method == 'POST':
        form = AdminLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password')
            
            if email == settings.ADMIN_EMAIL:
                if admin_auth.check_admin_password(password):
                    request.session['is_custom_admin'] = True
                    if request.user.is_authenticated:
                        logout(request)
                    return redirect('core:admin_dashboard')
                else:
                    messages.error(request, "Invalid admin credentials.")
            else:
                messages.error(request, "Invalid admin credentials.")
    else:
        form = AdminLoginForm()
        
    return render(request, 'core/admin_login.html', {'form': form})

def admin_dashboard_view(request):
    """
    Protected dashboard strictly for the custom admin.
    """
    if not request.session.get('is_custom_admin'):
        messages.error(request, "Restricted area. Please log in as admin.")
        return redirect('core:admin_login')
        
    # Fetch recent contact messages and the total count
    all_messages = ContactMessage.objects.all().order_by('-created_at')
    message_count = all_messages.count()
        
    return render(request, 'core/admin_dashboard.html', {
        'message_count': message_count,
    })

def admin_inquiries_view(request):
    """Protected page showing all contact inquiries"""
    if not request.session.get('is_custom_admin'):
        messages.error(request, "Restricted area.")
        return redirect('core:admin_login')
        
    query = request.GET.get('q', '')
    inquiries = ContactMessage.objects.all().order_by('-created_at')
    
    if query:
        from django.db.models import Q
        inquiries = inquiries.filter(
            Q(name__icontains=query) |
            Q(email__icontains=query) |
            Q(subject__icontains=query) |
            Q(message__icontains=query)
        )
        
    return render(request, 'core/admin_inquiries.html', {'inquiries': inquiries, 'search_query': query})

def admin_inquiry_delete_view(request, pk):
    """Securely deletes a contact message"""
    if not request.session.get('is_custom_admin'):
        messages.error(request, "Restricted area.")
        return redirect('core:admin_login')

    if request.method == 'POST':
        from django.shortcuts import get_object_or_404
        message = get_object_or_404(ContactMessage, pk=pk)
        message.delete()
        messages.success(request, "Message deleted successfully.")
        return redirect('core:admin_inquiries')

    return redirect('core:admin_inquiries')

def admin_users_view(request):
    """
    Protected page showing all registered users. strictly for the custom admin.
    """
    if not request.session.get('is_custom_admin'):
        messages.error(request, "Restricted area. Please log in as admin.")
        return redirect('core:admin_login')
        
    query = request.GET.get('q', '')
    users = User.objects.all()
    
    if query:
        from django.db.models import Q
        users = users.filter(
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query) |
            Q(email__icontains=query) |
            Q(username__icontains=query)
        )
        
    users = users.order_by('-date_joined')
    return render(request, 'core/admin_users.html', {'users': users, 'search_query': query})

def admin_brands_view(request):
    """Protected page showing all brands"""
    if not request.session.get('is_custom_admin'):
        messages.error(request, "Restricted area.")
        return redirect('core:admin_login')
        
    query = request.GET.get('q', '')
    brands = Brand.objects.all()
    
    if query:
        from django.db.models import Q
        brands = brands.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query)
        )
        
    brands = brands.order_by('name')
    return render(request, 'core/admin_brands.html', {'brands': brands, 'search_query': query})

def admin_brand_form_view(request, pk=None):
    if not request.session.get('is_custom_admin'):
        messages.error(request, "Restricted area.")
        return redirect('core:admin_login')

    if pk:
        from django.shortcuts import get_object_or_404
        brand = get_object_or_404(Brand, pk=pk)
        title = "Edit Brand"
    else:
        brand = None
        title = "Add Brand"

    if request.method == 'POST':
        form = BrandForm(request.POST, request.FILES, instance=brand)
        if form.is_valid():
            form.save()
            messages.success(request, f"Brand '{form.cleaned_data.get('name')}' saved successfully.")
            return redirect('core:admin_brands')
    else:
        form = BrandForm(instance=brand)

    return render(request, 'core/admin_brand_form.html', {'form': form, 'title': title, 'brand': brand})

def admin_brand_delete_view(request, pk):
    if not request.session.get('is_custom_admin'):
        messages.error(request, "Restricted area.")
        return redirect('core:admin_login')

    if request.method == 'POST':
        from django.shortcuts import get_object_or_404
        brand = get_object_or_404(Brand, pk=pk)
        name = brand.name
        brand.delete()
        messages.success(request, f"Brand '{name}' deleted successfully.")
        return redirect('core:admin_brands')

    return redirect('core:admin_brands')

def admin_products_view(request):
    """Protected page showing all products"""
    if not request.session.get('is_custom_admin'):
        messages.error(request, "Restricted area.")
        return redirect('core:admin_login')
        
    query = request.GET.get('q', '')
    products = Product.objects.all().select_related('brand')
    
    if query:
        from django.db.models import Q
        products = products.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(brand__name__icontains=query)
        )
        
    products = products.order_by('name')
    return render(request, 'core/admin_products.html', {'products': products, 'search_query': query})

def admin_product_form_view(request, pk=None):
    if not request.session.get('is_custom_admin'):
        messages.error(request, "Restricted area.")
        return redirect('core:admin_login')

    if pk:
        from django.shortcuts import get_object_or_404
        product = get_object_or_404(Product, pk=pk)
        title = "Edit Product"
    else:
        product = None
        title = "Add Product"

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, f"Product '{form.cleaned_data.get('name')}' saved successfully.")
            return redirect('core:admin_products')
    else:
        form = ProductForm(instance=product)

    return render(request, 'core/admin_product_form.html', {'form': form, 'title': title, 'product': product})

def admin_product_delete_view(request, pk):
    if not request.session.get('is_custom_admin'):
        messages.error(request, "Restricted area.")
        return redirect('core:admin_login')

    if request.method == 'POST':
        from django.shortcuts import get_object_or_404
        product = get_object_or_404(Product, pk=pk)
        name = product.name
        product.delete()
        messages.success(request, f"Product '{name}' deleted successfully.")
        return redirect('core:admin_products')

    return redirect('core:admin_products')

def admin_logout_view(request):
    """
    Specific logout view for the custom admin.
    """
    if 'is_custom_admin' in request.session:
        del request.session['is_custom_admin']
    # Also log out any Django user just in case
    logout(request)
    messages.info(request, "Admin logged out successfully.")
    return redirect('core:home')

def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out safely.")
    return redirect('core:home')

def profile_view(request):
    if not request.user.is_authenticated:
        return redirect('core:login')
        
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            user = form.save()
            # Ensure username is kept in sync with the updated email (if they changed it)
            if user.email != user.username:
                user.username = user.email
                user.save()
            messages.success(request, "Your profile has been updated.")
            return redirect('core:profile')
    else:
        form = UserProfileForm(instance=request.user)
        
    return render(request, 'core/profile.html', {'form': form})

from django.http import JsonResponse
import json

def resend_otp_view(request):
    if request.method == 'POST':
        email = request.session.get('auth_email')
        if not email:
            return JsonResponse({'status': 'error', 'message': 'Session expired. Please start over.'}, status=400)
            
        # Check if the user is in a valid flow (signup or reset password)
        otp_req, created = OTPRequest.objects.get_or_create(email=email)
        
        # Enforce rate limiting - simple server-side protection
        # We assume frontend handles the 60s cooldown, but to be safe:
        from django.utils import timezone
        import datetime
        
        # Since created_at updates on creation, not necessarily on generation, 
        # we will just regenerate. The model could be enhanced with a `last_sent` field if strict backend rate limiting is needed.
        # Here we trust the UI for the 60s cooldown for now.

        otp_code = otp_req.generate_otp()
        is_reset = request.session.get('is_password_reset', False)
        is_reactivation = request.session.get('is_reactivation', False)
        
        if is_reactivation:
            subject = 'Reactivate Your Onesto Enterprises Account'
            context_msg = "You requested to reactivate your deactivated account. Please use the verification code below to confirm this action."
        elif is_reset:
            subject = 'Your Password Reset Code'
            context_msg = "We received a request to reset the password associated with your account. Please use the verification code below to authorize this reset."
        else:
            subject = 'Your Signup Code for Onesto Enterprises'
            context_msg = "Welcome! You recently initiated the signup process. Please use the verification code below to complete your registration."

        text_msg, html_msg = get_otp_email_content(otp_code, context_msg)
        
        send_email_async(subject, text_msg, [email], html_message=html_msg)
        return JsonResponse({'status': 'success', 'message': 'A new OTP has been sent successfully.'})
            
    return JsonResponse({'status': 'error', 'message': 'Invalid request method.'}, status=405)

@require_POST
def deactivate_account_view(request):
    """Deactivate user account"""
    if not request.user.is_authenticated:
        return redirect('core:login')
        
    user = request.user
    user.is_active = False
    user.save()
    logout(request)
    messages.info(request, "Your account has been deactivated. You will need an OTP to reactivate it when you next log in.")
    return redirect('core:home')
