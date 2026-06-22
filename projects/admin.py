from django.contrib import admin

from .models import Project, ProjectImage


class ProjectImageInline(admin.TabularInline):
	model = ProjectImage
	extra = 1


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
	list_display = ("title", "category", "location", "completion_date", "is_featured")
	list_filter = ("category", "is_featured")
	search_fields = ("title", "client", "location")
	prepopulated_fields = {"slug": ("title",)}
	inlines = [ProjectImageInline]


@admin.register(ProjectImage)
class ProjectImageAdmin(admin.ModelAdmin):
	list_display = ("project", "caption", "display_order")
