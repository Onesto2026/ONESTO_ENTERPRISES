from django.db import models
from django.utils.text import slugify
from django.urls import reverse

class Service(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    brief = models.CharField(max_length=300, help_text="Short description for the list view")
    description = models.TextField(help_text="Full detail description")
    image = models.ImageField(upload_to='services/', blank=True, null=True)
    meta_description = models.CharField(max_length=160, blank=True, help_text="SEO Meta Description")

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('services:service_detail', kwargs={'slug': self.slug})

    def __str__(self):
        return self.title

class Certification(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='certifications/', blank=True, null=True)

    def __str__(self):
        return self.title

class Brand(models.Model):
    name = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField(blank=True, help_text="Short description of the brand")
    image = models.ImageField(upload_to='brands/', blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, related_name='products')
    description = models.TextField(blank=True, null=True, help_text="Full product details")
    image = models.ImageField(upload_to='products/', blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            # ensure unique slug by appending brand slug if we wanted, but basic title is fine
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.brand.name})"
