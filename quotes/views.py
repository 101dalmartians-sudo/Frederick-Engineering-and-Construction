from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import QuoteRequestForm


def request_quote(request):
	if request.method == "POST":
		form = QuoteRequestForm(request.POST, request.FILES)
		if form.is_valid():
			form.save()
			messages.success(request, "Quote request submitted successfully.")
			return redirect("quotes:request")
	else:
		form = QuoteRequestForm()
	return render(
		request,
		"quotes/request.html",
		{
			"form": form,
			"page_title": "Get A Quote",
			"meta_description": "Request a project quote from Frederick Engineering and Construction.",
		},
	)
