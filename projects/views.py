from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, render

from .models import Project


def project_list(request):
	category = request.GET.get("category", "")
	projects = Project.objects.exclude(project_status=Project.STATUS_PLANNED)
	if category:
		projects = projects.filter(category=category)
	paginator = Paginator(projects, 9)
	page_obj = paginator.get_page(request.GET.get("page"))
	return render(
		request,
		"projects/list.html",
		{
			"page_obj": page_obj,
			"selected_category": category,
			"categories": Project.CATEGORY_CHOICES,
			"page_title": "Projects",
			"meta_description": "Portfolio of engineering, construction, fuel transport and infrastructure projects.",
		},
	)


def project_detail(request, slug):
	project = get_object_or_404(Project, slug=slug)
	return render(
		request,
		"projects/detail.html",
		{
			"project": project,
			"page_title": project.title,
			"meta_description": project.short_description,
		},
	)
