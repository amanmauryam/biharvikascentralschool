import uuid
from io import BytesIO
from django.core.files.base import ContentFile
from django.core.validators import FileExtensionValidator
from django.db import models
from django.utils.text import slugify
from PIL import Image, ImageOps
from django.core.files.base import ContentFile
import os
from django.conf import settings
from django_ckeditor_5.fields import CKEditor5Field
from django.urls import reverse

class GalleryCategory(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class GalleryImage(models.Model):
    category = models.ForeignKey(
        GalleryCategory,
        on_delete=models.CASCADE,
        related_name="gallery",
    )
    image = models.ImageField(
        upload_to="gallery_images/",
        validators=[
            FileExtensionValidator(
                allowed_extensions=["jpg", "jpeg", "png", "webp", "jfif"]
            )
        ],
        blank=True,
        null=True,
    )
    title = models.CharField(max_length=255, blank=True, null=True)
    caption = models.CharField(max_length=255, blank=True, null=True)
    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(blank=True, null=True)
    def __str__(self):
            return self.title
    def save(self, *args, **kwargs):
        # Sirf tab convert karo jab naya upload ho ya image field badla ho
        should_process = False
        if self.image and (self._state.adding or self._image_changed()):
            should_process = True

        if should_process:
            self.image.seek(0)
            img = Image.open(self.image)
            img = ImageOps.exif_transpose(img)

            if img.mode in ("RGBA", "LA", "P"):
                img = img.convert("RGB")

            img.thumbnail((1200, 1200))

            buffer = BytesIO()
            img.save(buffer, format="WEBP", quality=80, optimize=True)

            cat_slug = slugify(self.category.name) or "gallery"
            filename = f"{cat_slug}-{uuid.uuid4().hex[:8]}.webp"

            # Save without triggering a second full model save loop
            self.image.save(filename, ContentFile(buffer.getvalue()), save=False)

        super().save(*args, **kwargs)

    def _image_changed(self):
        if not self.pk:
            return bool(self.image)
        old = GalleryImage.objects.filter(pk=self.pk).values_list("image", flat=True).first()
        return bool(self.image and self.image.name != old)

class NoticeCategory(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

class Notice(models.Model):
    category = models.ForeignKey(
        NoticeCategory,
        on_delete=models.CASCADE,
        related_name="notices",
    )
    title = models.CharField(max_length=255)
    content = models.TextField()
    is_featured = models.BooleanField(default=False)
    created_at = models.DateField(auto_now_add=True)
    def __str__(self):
        return self.title

class Blogcategory(models.Model):
    name = models.CharField(max_length =100)
    slug = models.SlugField(unique = True, blank =True)
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)    
    def __str__(self):
        return self.name  


class Blog(models.Model):
    # Core content
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True,max_length=200)
    content = CKEditor5Field("Content", config_name="default")
    category = models.ForeignKey(
        "Blogcategory",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="blogs"
    )

    # SEO fields
    meta_title = models.CharField(max_length=70, blank=True, help_text="SEO title (max 70 chars)")
    meta_description = models.CharField(max_length=160, blank=True, help_text="SEO description (max 160 chars)")
    excerpt = models.TextField(blank=True)
    # Media
    image = models.ImageField(
        upload_to="blog_images/",
        validators=[
            FileExtensionValidator(
                allowed_extensions=["jpg", "jpeg", "png", "webp"]
            )
        ],
        blank=True,
        null=True,
    )
    is_active = models.BooleanField(default=True)
    # Author & timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_featured = models.BooleanField(default=False)
    # Category relationship (optional, if you want blogs grouped)
    
    def get_absolute_url(self):
     return reverse(
        "blog_detail",
        kwargs={
            "slug": self.slug,
        },
    )
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)

        super().save(*args, **kwargs)

        # Process image if uploaded
        if self.image and self.image.name:
            try:
                img = Image.open(self.image.path)

                if img.mode in ("RGBA", "P"):
                    img = img.convert("RGB")

                img.thumbnail((1200, 1200))

                buffer = BytesIO()
                img.save(
                    buffer,
                    format="WEBP",
                    quality=80,
                    optimize=True,
                )

                filename = os.path.splitext(
                    os.path.basename(self.image.name)
                )[0] + ".webp"

                self.image.save(
                    filename,
                    ContentFile(buffer.getvalue()),
                    save=False,
                )

                super().save(update_fields=["image"])
            except Exception as e:
                print(f"Image processing skipped: {e}")

    def __str__(self):
        return self.title
    

class Lead(models.Model):
    parent_name = models.CharField(max_length=255)
    phone = models.CharField(max_length=13)
    student_name = models.CharField(max_length=255)
    student_applied_for = models.CharField(max_length=255)
    message = models.TextField(blank=True,null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
            return self.parent_name

