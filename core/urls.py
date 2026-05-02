from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('login/', views.login_view, name='login'),
    path('login-password/', views.login_password_view, name='login_password'),
    path('verify/', views.verify_otp, name='verify_otp'),
    path('complete-profile/', views.complete_profile_view, name='complete_profile'),
    path('forgot-password/', views.forgot_password_view, name='forgot_password'),
    path('forgot-password-seamless/', views.forgot_password_seamless_view, name='forgot_password_seamless'),
    path('reset-password/', views.reset_password_view, name='reset_password'),
    path('admin-login/', views.admin_login_view, name='admin_login'),
    path('admin-dashboard/', views.admin_dashboard_view, name='admin_dashboard'),
    path('admin-inquiries/', views.admin_inquiries_view, name='admin_inquiries'),
    path('admin-inquiries/<int:pk>/delete/', views.admin_inquiry_delete_view, name='admin_inquiry_delete'),
    path('admin-users/', views.admin_users_view, name='admin_users'),
    path('admin-brands/', views.admin_brands_view, name='admin_brands'),
    path('admin-brands/add/', views.admin_brand_form_view, name='admin_brand_add'),
    path('admin-brands/<int:pk>/edit/', views.admin_brand_form_view, name='admin_brand_edit'),
    path('admin-brands/<int:pk>/delete/', views.admin_brand_delete_view, name='admin_brand_delete'),
    path('admin-products/', views.admin_products_view, name='admin_products'),
    path('admin-products/add/', views.admin_product_form_view, name='admin_product_add'),
    path('admin-products/<int:pk>/edit/', views.admin_product_form_view, name='admin_product_edit'),
    path('admin-products/<int:pk>/delete/', views.admin_product_delete_view, name='admin_product_delete'),
    path('admin-logout/', views.admin_logout_view, name='admin_logout'),
    path('profile/', views.profile_view, name='profile'),
    path('deactivate-account/', views.deactivate_account_view, name='deactivate_account'),
    path('logout/', views.logout_view, name='logout'),
    path('resend-otp/', views.resend_otp_view, name='resend_otp'),
]
