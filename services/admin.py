from django.contrib import admin
from .models import Service, Certification, Brand, Product

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug')
    prepopulated_fields = {'slug': ('title',)}

@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ('title',)

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'brand', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    list_filter = ('brand',)
