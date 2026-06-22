from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import ContactRequestForm

try:
	from portal.models import ContactPageContent
except Exception:  # pragma: no cover
	ContactPageContent = None


def contact_page(request):
	contact_page_content = ContactPageContent.get_solo() if ContactPageContent else None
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
			"contact_page_content": contact_page_content,
			"page_title": "Contact",
			"meta_description": "Contact Frederick Engineering and Construction for engineering and fuel transport solutions.",
		},
	)
