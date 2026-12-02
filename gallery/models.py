from django.db import models
from django.utils.text import slugify
from .utils import compress_image


class Photo(models.Model):
    title = models.CharField(max_length=120, blank=True)
    image = models.ImageField(upload_to="photos/")
    uploaded_at = models.DateTimeField(auto_now_add=True)
    inc = int 
    def save(self, *args, **kwargs):
        if self.image and hasattr(self.image.file, "content_type"):
            slug = "Ha-Meem-Group-" #slugify(self.title) or "photo"
            renamed = f"{slug}-{self.title}"
            self.image = compress_image(
                self.image.file,
                filename=renamed,
                output_format="WEBP"


            )
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title or f"Photo {self.pk}"