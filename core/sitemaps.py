from django.contrib.sitemaps import Sitemap
from django.urls import reverse

class StaticSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self):
        return ['core:home', 'core:about', 'core:contact', 'services:services_list']

    def location(self, item):
        return reverse(item)
