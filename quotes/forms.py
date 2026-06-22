from django import forms

from .models import QuoteRequest


class QuoteRequestForm(forms.ModelForm):
    class Meta:
        model = QuoteRequest
        fields = [
            "company_name",
            "contact_person",
            "phone",
            "email",
            "service_type",
            "project_description",
            "budget_range",
            "location",
            "attachment",
        ]
        widgets = {
            "project_description": forms.Textarea(attrs={"rows": 5}),
        }
