from django.contrib import admin

from .models import CareerOpportunity, JobApplication


@admin.register(CareerOpportunity)
class CareerOpportunityAdmin(admin.ModelAdmin):
	list_display = ("title", "department", "location", "employment_type", "is_active", "posted_on")
	list_filter = ("is_active", "department", "employment_type")
	search_fields = ("title", "department", "location")


@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
	list_display = ("full_name", "opportunity", "email", "phone", "submitted_at")
	search_fields = ("full_name", "email", "phone")
	list_filter = ("opportunity",)
