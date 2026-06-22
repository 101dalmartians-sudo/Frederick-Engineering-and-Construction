from django.http import HttpResponse
from django.shortcuts import render

from projects.models import Project
from services.models import Service
from testimonials.models import Testimonial

from .models import ClientLogo, TeamMember, TimelineEvent


def home(request):
	featured_services = Service.objects.filter(is_featured=True)[:3]
	services = Service.objects.all()[:5]
	featured_projects = Project.objects.filter(is_featured=True)[:6]
	testimonials = Testimonial.objects.filter(is_featured=True)[:6]
	clients = ClientLogo.objects.all()[:12]
	return render(
		request,
		"core/home.html",
		{
			"featured_services": featured_services,
			"services": services,
			"featured_projects": featured_projects,
			"testimonials": testimonials,
			"clients": clients,
			"page_title": "Frederick Engineering and Construction",
			"meta_description": "Engineering, construction and fuel transport solutions across Southern Africa.",
		},
	)


def about(request):
	return render(
		request,
		"core/about.html",
		{
			"team": TeamMember.objects.all(),
			"timeline_events": TimelineEvent.objects.all(),
			"page_title": "About Us",
			"meta_description": "Learn about Frederick Engineering and Construction history, values, and leadership.",
		},
	)


def safety(request):
	return render(
		request,
		"core/safety.html",
		{
			"page_title": "Safety",
			"meta_description": "Safety standards, compliance and environmental responsibility.",
		},
	)


def robots_txt(request):
	content = "User-agent: *\nAllow: /\nSitemap: /sitemap.xml\n"
	return HttpResponse(content, content_type="text/plain")
