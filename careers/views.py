from django.contrib import messages
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render

from .forms import JobApplicationForm
from .models import CareerOpportunity


def career_list(request):
	openings = CareerOpportunity.objects.filter(status=CareerOpportunity.STATUS_OPEN)
	paginator = Paginator(openings, 10)
	page_obj = paginator.get_page(request.GET.get("page"))
	return render(
		request,
		"careers/list.html",
		{
			"page_obj": page_obj,
			"page_title": "Careers",
			"meta_description": "Explore career opportunities at Frederick Engineering and Construction.",
		},
	)


def apply_job(request, pk):
	opportunity = get_object_or_404(CareerOpportunity, pk=pk, status=CareerOpportunity.STATUS_OPEN)
	if request.method == "POST":
		form = JobApplicationForm(request.POST, request.FILES)
		if form.is_valid():
			application = form.save(commit=False)
			application.opportunity = opportunity
			application.save()
			messages.success(request, "Application submitted successfully.")
			return redirect("careers:list")
	else:
		form = JobApplicationForm()
	return render(
		request,
		"careers/apply.html",
		{
			"opportunity": opportunity,
			"form": form,
			"page_title": f"Apply - {opportunity.title}",
			"meta_description": "Apply for career opportunities.",
		},
	)
