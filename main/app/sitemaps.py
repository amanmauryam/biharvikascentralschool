from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import Blog



class StaticSitemap(Sitemap):
    priority = 1.0
    changefreq = "weekly"

    def items(self):
        return [
            "home",
            "about",
            "blog",
            "contact",
            "academics",
            "facilities",
            "gallery",
            "notices",
            "admissions"
            
        ]

    def location(self, item):
        return reverse(item)



class BlogSitemap(Sitemap):
    priority = 0.9
    changefreq = "monthly"

    def items(self):
        return Blog.objects.order_by("-created_at")

    def lastmod(self, obj):
        return obj.updated_at

sitemaps = {
     "static": StaticSitemap,
     "blogs":BlogSitemap,
 
}