from careers.models import CareerOpportunity, JobApplication
from contact.models import ContactRequest
from projects.models import Project
from quotes.models import QuoteRequest

from .models import ContentBlock


def global_content(request):
    blocks = {item.key: item.content for item in ContentBlock.objects.all()}
    dashboard_stats = {
        "total_projects": Project.objects.count(),
        "active_vacancies": CareerOpportunity.objects.filter(is_active=True).count(),
        "pending_quotes": QuoteRequest.objects.filter(status="pending").count(),
        "contact_requests": ContactRequest.objects.count(),
    }
    recent_applications = JobApplication.objects.select_related("opportunity")[:5]
    return {
        "content_blocks": blocks,
        "dashboard_stats": dashboard_stats,
        "recent_applications": recent_applications,
    }
