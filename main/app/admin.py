from django.contrib import admin

from app.models import GalleryCategory, GalleryImage

# Register your models here.
admin.site.register(GalleryCategory)
admin.site.register(GalleryImage)