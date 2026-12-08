from django.contrib import admin
from .models import Festival

@admin.register(Festival)
class FestivalAdmin(admin.ModelAdmin):
    list_display = ("name", "country", "region", "month", "category")
    list_filter = ("region", "category", "month")
    search_fields = ("name", "country", "summary")
    prepopulated_fields = {"slug": ("name",)}
