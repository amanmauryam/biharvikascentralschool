import uuid
from io import BytesIO
from django.core.files.base import ContentFile
from django.core.validators import FileExtensionValidator
from django.db import models
from django.utils.text import slugify
from PIL import Image, ImageOps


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