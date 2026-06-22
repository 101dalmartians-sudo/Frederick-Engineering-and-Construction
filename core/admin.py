from django.contrib import admin

from .models import ClientLogo, ContentBlock, TeamMember, TimelineEvent

admin.site.site_header = "Frederick Engineering and Construction Admin"
admin.site.site_title = "Frederick Admin"
admin.site.index_title = "Corporate Website Management"


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
	list_display = ("full_name", "role", "display_order")
	search_fields = ("full_name", "role")
	ordering = ("display_order",)


@admin.register(TimelineEvent)
class TimelineEventAdmin(admin.ModelAdmin):
	list_display = ("year", "title", "display_order")
	ordering = ("display_order",)


@admin.register(ClientLogo)
class ClientLogoAdmin(admin.ModelAdmin):
	list_display = ("name", "display_order")
	ordering = ("display_order",)


@admin.register(ContentBlock)
class ContentBlockAdmin(admin.ModelAdmin):
	list_display = ("key", "title", "updated_at")
	search_fields = ("key", "title", "content")
