from careers.models import CareerOpportunity, JobApplication
from contact.models import ContactRequest
from projects.models import Project
from quotes.models import QuoteRequest

from .models import ContentBlock

try:
    from portal.models import AdminProfile, WebsiteSetting
except Exception:  # pragma: no cover
    AdminProfile = None
    WebsiteSetting = None


def global_content(request):
    blocks = {item.key: item.content for item in ContentBlock.objects.all()}
    settings_obj = WebsiteSetting.get_solo() if WebsiteSetting else None

    portal_profile = None
    show_dashboard_links = False
    if request.user.is_authenticated and AdminProfile:
        portal_profile = getattr(request.user, "admin_profile", None)
        show_dashboard_links = bool(portal_profile and portal_profile.is_approved)

    edit_shortcut_map = {
        "core:home": "portal:homepage_content",
        "core:about": "portal:about_content",
        "services:list": "portal:services_list",
        "projects:list": "portal:projects_list",
        "careers:list": "portal:careers_list",
        "contact:page": "portal:contact_page_content",
        "quotes:request": "portal:quotes_list",
    }

    current_url_name = None
    if request.resolver_match:
        current_url_name = f"{request.resolver_match.namespace}:{request.resolver_match.url_name}"

    edit_shortcut_url_name = edit_shortcut_map.get(current_url_name)

    dashboard_stats = {
        "total_projects": Project.objects.count(),
        "active_vacancies": CareerOpportunity.objects.filter(is_active=True).count(),
        "pending_quotes": QuoteRequest.objects.filter(status=QuoteRequest.STATUS_NEW).count(),
        "contact_requests": ContactRequest.objects.count(),
    }
    recent_applications = JobApplication.objects.select_related("opportunity")[:5]
    return {
        "content_blocks": blocks,
        "dashboard_stats": dashboard_stats,
        "recent_applications": recent_applications,
        "website_settings": settings_obj,
        "portal_profile": portal_profile,
        "show_dashboard_links": show_dashboard_links,
        "edit_shortcut_url_name": edit_shortcut_url_name,
    }
