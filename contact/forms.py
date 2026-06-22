from django import forms

from .models import ContactRequest


class ContactRequestForm(forms.ModelForm):
    class Meta:
        model = ContactRequest
        fields = ["name", "company", "email", "phone", "service_required", "message"]
        widgets = {
            "message": forms.Textarea(attrs={"rows": 5}),
        }
