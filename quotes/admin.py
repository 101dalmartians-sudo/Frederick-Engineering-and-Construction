from django.contrib import admin

from .models import QuoteRequest


@admin.register(QuoteRequest)
class QuoteRequestAdmin(admin.ModelAdmin):
	list_display = ("company_name", "contact_person", "service_type", "budget_range", "status", "created_at")
	list_filter = ("service_type", "status")
	search_fields = ("company_name", "contact_person", "email", "location")
