from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, render

from projects.models import Project

from .models import Service


def service_list(request):
	query = request.GET.get("q", "").strip()
	services = Service.objects.filter(status=Service.STATUS_ACTIVE)
	if query:
		services = services.filter(Q(name__icontains=query) | Q(description__icontains=query))
	paginator = Paginator(services, 6)
	page_obj = paginator.get_page(request.GET.get("page"))
	return render(
		request,
		"services/list.html",
		{
			"page_obj": page_obj,
			"query": query,
			"page_title": "Services",
			"meta_description": "Engineering, construction, fuel transport, project management and contract delivery services.",
		},
	)


def service_detail(request, slug):
	service = get_object_or_404(Service, slug=slug, status=Service.STATUS_ACTIVE)
	related_projects = Project.objects.filter(category=service.category).order_by("-completion_date")[:3]
	benefits = [item.strip() for item in service.benefits.splitlines() if item.strip()]
	return render(
		request,
		"services/detail.html",
		{
			"service": service,
			"benefits": benefits,
			"related_projects": related_projects,
			"page_title": service.name,
			"meta_description": service.short_description,
		},
	)
