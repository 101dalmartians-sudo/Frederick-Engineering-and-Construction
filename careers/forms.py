from django import forms

from .models import JobApplication


class JobApplicationForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        fields = ["full_name", "email", "phone", "cover_letter", "cv", "certifications"]
        widgets = {
            "cover_letter": forms.Textarea(attrs={"rows": 5}),
        }
