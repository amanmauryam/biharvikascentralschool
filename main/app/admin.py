from django.contrib import admin

from app.models import GalleryCategory, GalleryImage,NoticeCategory,Notice,Blogcategory,Blog,Lead

# Register your models here.
admin.site.register(GalleryCategory)
admin.site.register(GalleryImage)
admin.site.register(NoticeCategory)
admin.site.register(Notice)
admin.site.register(Blogcategory)
admin.site.register(Blog)
admin.site.register(Lead)