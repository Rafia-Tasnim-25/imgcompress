import uuid
from django.db import models
from django.utils.text import slugify
from .utils import compress_image


class Photo(models.Model):
    title = models.CharField(max_length=120, blank=True)
    image = models.ImageField(upload_to="photos/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if self.image and hasattr(self.image.file, "content_type"):
            title_slug = slugify(self.title) or "photo"
            unique_num = uuid.uuid4().hex[:8]
            renamed = f"{title_slug}-{unique_num}"

            # Generate compressed image in memory without assigning back to self.image
            compressed_file = compress_image(
                self.image.file,
                filename=renamed,
                output_format="WEBP",
            )
            # Use `compressed_file` here if needed (e.g., for response/preview/other field),
            # while `self.image` remains the original uploaded file.
            _ = compressed_file

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title or f"Photo {self.pk}"