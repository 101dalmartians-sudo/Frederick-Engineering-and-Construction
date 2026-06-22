from django.contrib import admin

from .models import ContactRequest


@admin.register(ContactRequest)
class ContactRequestAdmin(admin.ModelAdmin):
	list_display = ("name", "company", "email", "service_required", "created_at", "is_resolved")
	list_filter = ("is_resolved",)
	search_fields = ("name", "company", "email", "service_required")
