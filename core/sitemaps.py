from django.contrib.sitemaps import Sitemap
from django.urls import reverse


class StaticViewSitemap(Sitemap):
    priority = 0.8
    changefreq = "weekly"

    def items(self):
        return [
            "core:home",
            "core:about",
            "core:safety",
            "services:list",
            "projects:list",
            "careers:list",
            "contact:page",
            "quotes:request",
        ]

    def location(self, item):
        return reverse(item)
