from django.urls import path
from . import views

app_name = 'services'

urlpatterns = [
    path('', views.services_list, name='services_list'),
    path('<slug:slug>/', views.service_detail, name='service_detail'),
    path('brand/<slug:slug>/', views.brand_detail, name='brand_detail'),
]
