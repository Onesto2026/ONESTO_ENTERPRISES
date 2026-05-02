from django.shortcuts import render, get_object_or_404
from .models import Service, Certification, Brand

def services_list(request):
    services = Service.objects.all()
    certifications = Certification.objects.all()
    brands = Brand.objects.all().order_by('name')
    return render(request, 'services/services.html', {
        'services': services, 
        'certifications': certifications,
        'brands': brands
    })

def service_detail(request, slug):
    service = get_object_or_404(Service, slug=slug)
    return render(request, 'services/service_detail.html', {'service': service})

def brand_detail(request, slug):
    brand = get_object_or_404(Brand, slug=slug)
    products = brand.products.all().order_by('name')
    return render(request, 'services/brand_detail.html', {'brand': brand, 'products': products})
