from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import AuthenticationForm, SetPasswordForm
from django.contrib.auth.password_validation import validate_password

from careers.models import CareerOpportunity
from contact.models import ContactRequest
from projects.models import Project
from quotes.models import QuoteRequest
from services.models import Service
from testimonials.models import Testimonial

from .models import AboutContent, AdminProfile, ContactPageContent, HomepageContent, MediaAsset, WebsiteSetting

User = get_user_model()


class AdminLoginForm(AuthenticationForm):
    remember_me = forms.BooleanField(required=False, initial=False)


class AdminRegistrationForm(forms.Form):
    ROLE_CHOICES = [
        (AdminProfile.ROLE_FOUNDER, "Founder Administrator"),
        (AdminProfile.ROLE_OPERATIONS, "Operations Administrator"),
    ]

    first_name = forms.CharField(max_length=150)
    last_name = forms.CharField(max_length=150)
    username = forms.CharField(max_length=150)
    email = forms.EmailField()
    role = forms.ChoiceField(choices=ROLE_CHOICES)
    password1 = forms.CharField(widget=forms.PasswordInput)
    password2 = forms.CharField(widget=forms.PasswordInput)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        founder_exists = AdminProfile.objects.filter(role=AdminProfile.ROLE_FOUNDER).exists()
        if founder_exists:
            self.fields["role"].choices = [(AdminProfile.ROLE_OPERATIONS, "Operations Administrator")]
            self.fields["role"].initial = AdminProfile.ROLE_OPERATIONS

    def clean_username(self):
        username = self.cleaned_data["username"].strip()
        if User.objects.filter(username__iexact=username).exists():
            raise forms.ValidationError("Username already exists.")
        return username

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Email already exists.")
        return email

    def clean(self):
        cleaned = super().clean()

        if AdminProfile.objects.count() >= 2:
            raise forms.ValidationError("Maximum administrator capacity reached.")

        role = cleaned.get("role")
        if role == AdminProfile.ROLE_FOUNDER and AdminProfile.objects.filter(role=AdminProfile.ROLE_FOUNDER).exists():
            raise forms.ValidationError("Founder Administrator already exists.")

        if role == AdminProfile.ROLE_OPERATIONS and AdminProfile.objects.filter(role=AdminProfile.ROLE_OPERATIONS).exists():
            raise forms.ValidationError("Operations Administrator already exists.")

        password1 = cleaned.get("password1")
        password2 = cleaned.get("password2")
        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("Passwords do not match.")
        if password1:
            validate_password(password1)

        return cleaned

    def save(self):
        role = self.cleaned_data["role"]
        user = User.objects.create_user(
            username=self.cleaned_data["username"],
            email=self.cleaned_data["email"],
            password=self.cleaned_data["password1"],
            first_name=self.cleaned_data["first_name"],
            last_name=self.cleaned_data["last_name"],
            is_active=True,
        )

        status = AdminProfile.STATUS_APPROVED if role == AdminProfile.ROLE_FOUNDER else AdminProfile.STATUS_PENDING
        AdminProfile.objects.create(user=user, role=role, status=status)
        return user


class HomepageContentForm(forms.ModelForm):
    class Meta:
        model = HomepageContent
        fields = "__all__"
        widgets = {
            "hero_subtitle": forms.Textarea(attrs={"rows": 3}),
            "homepage_statistics": forms.Textarea(attrs={"rows": 4}),
            "about_section_preview": forms.Textarea(attrs={"rows": 4}),
            "cta_banner_text": forms.Textarea(attrs={"rows": 3}),
        }


class AboutContentForm(forms.ModelForm):
    class Meta:
        model = AboutContent
        fields = "__all__"
        widgets = {
            "company_overview": forms.Textarea(attrs={"rows": 4}),
            "mission": forms.Textarea(attrs={"rows": 3}),
            "vision": forms.Textarea(attrs={"rows": 3}),
            "core_values": forms.Textarea(attrs={"rows": 4}),
            "why_choose_us": forms.Textarea(attrs={"rows": 4}),
            "managing_director_message": forms.Textarea(attrs={"rows": 4}),
            "team_section": forms.Textarea(attrs={"rows": 4}),
        }


class ContactPageContentForm(forms.ModelForm):
    class Meta:
        model = ContactPageContent
        fields = "__all__"
        widgets = {
            "page_subtitle": forms.Textarea(attrs={"rows": 3}),
            "contact_description": forms.Textarea(attrs={"rows": 3}),
            "business_hours": forms.Textarea(attrs={"rows": 3}),
            "contact_form_description": forms.Textarea(attrs={"rows": 3}),
            "cta_description": forms.Textarea(attrs={"rows": 3}),
        }


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = [
            "name",
            "slug",
            "category",
            "icon",
            "short_description",
            "description",
            "benefits",
            "hero_image",
            "image",
            "display_order",
            "status",
            "is_featured",
        ]


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = [
            "title",
            "slug",
            "client",
            "location",
            "category",
            "project_category",
            "completion_date",
            "short_description",
            "description",
            "scope_of_work",
            "outcomes",
            "challenges",
            "cover_image",
            "project_status",
            "is_featured",
            "display_order",
        ]
        widgets = {
            "completion_date": forms.DateInput(attrs={"type": "date"}),
        }


class TestimonialForm(forms.ModelForm):
    class Meta:
        model = Testimonial
        fields = [
            "client_name",
            "company",
            "position",
            "photo",
            "rating",
            "quote",
            "status",
            "is_featured",
            "display_order",
        ]


class CareerOpportunityForm(forms.ModelForm):
    class Meta:
        model = CareerOpportunity
        fields = [
            "title",
            "department",
            "location",
            "employment_type",
            "description",
            "requirements",
            "closing_date",
            "status",
            "display_order",
        ]
        widgets = {
            "closing_date": forms.DateInput(attrs={"type": "date"}),
        }


class QuoteStatusForm(forms.ModelForm):
    class Meta:
        model = QuoteRequest
        fields = ["status"]


class ContactStatusForm(forms.ModelForm):
    class Meta:
        model = ContactRequest
        fields = ["status", "is_archived", "is_resolved"]


class MediaAssetForm(forms.ModelForm):
    class Meta:
        model = MediaAsset
        fields = ["name", "file", "file_type"]

    def clean_file(self):
        file = self.cleaned_data["file"]
        allowed_ext = {".jpg", ".jpeg", ".png", ".webp", ".pdf", ".doc", ".docx"}
        lower_name = file.name.lower()
        if not any(lower_name.endswith(ext) for ext in allowed_ext):
            raise forms.ValidationError("Unsupported file type.")
        if file.size > 10 * 1024 * 1024:
            raise forms.ValidationError("File size must not exceed 10MB.")
        return file


class WebsiteSettingForm(forms.ModelForm):
    class Meta:
        model = WebsiteSetting
        fields = "__all__"


class AdminProfileDecisionForm(forms.ModelForm):
    class Meta:
        model = AdminProfile
        fields = ["status", "notes"]


class AdminPasswordResetForm(SetPasswordForm):
    pass
