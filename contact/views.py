from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import ContactRequestForm


def contact_page(request):
	if request.method == "POST":
		form = ContactRequestForm(request.POST)
		if form.is_valid():
			form.save()
			messages.success(request, "Your message was sent successfully.")
			return redirect("contact:page")
	else:
		form = ContactRequestForm()
	return render(
		request,
		"contact/page.html",
		{
			"form": form,
			"page_title": "Contact",
			"meta_description": "Contact Frederick Engineering and Construction for engineering and fuel transport solutions.",
		},
	)
