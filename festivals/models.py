from django.db import models
from django.utils.text import slugify

class Festival(models.Model):
    name = models.CharField(max_length=160, unique=True)
    slug = models.SlugField(max_length=180, unique=True, blank=True)
    country = models.CharField(max_length=100)
    region = models.CharField(max_length=60, default="World")
    month = models.CharField(max_length=40)
    category = models.CharField(max_length=60)
    summary = models.TextField()
    traditions = models.TextField()
    official_url = models.URLField()
    emoji = models.CharField(max_length=12, default="🎉")

    class Meta:
        ordering = ["name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} — {self.country}"
