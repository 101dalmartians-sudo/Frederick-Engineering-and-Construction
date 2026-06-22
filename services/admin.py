from django.contrib import admin

from .models import Service


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
	list_display = ("name", "category", "is_featured", "updated_at")
	list_filter = ("category", "is_featured")
	search_fields = ("name", "description")
	prepopulated_fields = {"slug": ("name",)}
