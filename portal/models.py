from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models


class AdminProfile(models.Model):
    ROLE_FOUNDER = "founder"
    ROLE_OPERATIONS = "operations"

    STATUS_PENDING = "pending"
    STATUS_APPROVED = "approved"
    STATUS_REJECTED = "rejected"
    STATUS_SUSPENDED = "suspended"

    ROLE_CHOICES = [
        (ROLE_FOUNDER, "Founder Administrator"),
        (ROLE_OPERATIONS, "Operations Administrator"),
    ]

    STATUS_CHOICES = [
        (STATUS_PENDING, "Pending"),
        (STATUS_APPROVED, "Approved"),
        (STATUS_REJECTED, "Rejected"),
        (STATUS_SUSPENDED, "Suspended"),
    ]

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="admin_profile")
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, unique=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING)
    approved_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        related_name="approved_admin_profiles",
        null=True,
        blank=True,
    )
    notes = models.TextField(blank=True)
    must_change_password = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["role"], name="unique_admin_role"),
        ]

    def clean(self):
        if not self.pk and AdminProfile.objects.count() >= 2:
            raise ValidationError("Maximum administrator capacity reached.")

        if self.role == self.ROLE_FOUNDER:
            qs = AdminProfile.objects.filter(role=self.ROLE_FOUNDER)
            if self.pk:
                qs = qs.exclude(pk=self.pk)
            if qs.exists():
                raise ValidationError("Founder Administrator already exists.")

        if self.role == self.ROLE_OPERATIONS:
            qs = AdminProfile.objects.filter(role=self.ROLE_OPERATIONS)
            if self.pk:
                qs = qs.exclude(pk=self.pk)
            if qs.exists():
                raise ValidationError("Operations Administrator already exists.")

    def save(self, *args, **kwargs):
        self.full_clean()
        if self.role == self.ROLE_FOUNDER:
            self.status = self.STATUS_APPROVED
        super().save(*args, **kwargs)

    @property
    def is_founder(self):
        return self.role == self.ROLE_FOUNDER

    @property
    def is_approved(self):
        return self.status == self.STATUS_APPROVED

    def __str__(self):
        return f"{self.get_role_display()} - {self.user.get_username()}"


class LoginActivity(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="login_activities")
    successful = models.BooleanField(default=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]


class HomepageContent(models.Model):
    hero_title = models.CharField(max_length=240, default="Engineering Solutions. Construction Excellence. Fueling Progress.")
    hero_subtitle = models.TextField(blank=True)
    hero_image = models.ImageField(upload_to="cms/home/", null=True, blank=True)
    primary_button_text = models.CharField(max_length=100, default="Our Services")
    primary_button_url = models.CharField(max_length=200, default="/services/")
    secondary_button_text = models.CharField(max_length=100, default="Get A Quote")
    secondary_button_url = models.CharField(max_length=200, default="/quote/")
    homepage_statistics = models.TextField(blank=True, help_text="One stat per line, e.g. Completed Projects: 120")
    about_section_preview = models.TextField(blank=True)
    cta_banner_heading = models.CharField(max_length=200, default="Ready To Start Your Next Project?")
    cta_banner_text = models.TextField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def get_solo(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class AboutContent(models.Model):
    company_overview = models.TextField(blank=True)
    mission = models.TextField(blank=True)
    vision = models.TextField(blank=True)
    core_values = models.TextField(blank=True, help_text="One value per line")
    why_choose_us = models.TextField(blank=True)
    managing_director_message = models.TextField(blank=True)
    team_section = models.TextField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def get_solo(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class WebsiteSetting(models.Model):
    company_name = models.CharField(max_length=160, default="Frederick Engineering and Construction")
    phone_numbers = models.CharField(max_length=255, blank=True)
    email_addresses = models.CharField(max_length=255, blank=True)
    physical_address = models.CharField(max_length=255, blank=True)
    facebook_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    footer_text = models.TextField(blank=True)
    google_maps_link = models.URLField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def get_solo(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class MediaAsset(models.Model):
    TYPE_IMAGE = "image"
    TYPE_DOCUMENT = "document"

    TYPE_CHOICES = [
        (TYPE_IMAGE, "Image"),
        (TYPE_DOCUMENT, "Document"),
    ]

    name = models.CharField(max_length=160)
    file = models.FileField(upload_to="cms/media/")
    file_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default=TYPE_DOCUMENT)
    uploaded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.name


class ContactPageContent(models.Model):
    page_title = models.CharField(max_length=160, default="Contact Us")
    page_subtitle = models.TextField(blank=True)
    contact_description = models.TextField(blank=True)

    office_address_title = models.CharField(max_length=120, default="Office Address")
    office_address = models.CharField(max_length=255, blank=True)
    phone_number_1 = models.CharField(max_length=50, blank=True)
    phone_number_2 = models.CharField(max_length=50, blank=True)
    email_address_1 = models.EmailField(blank=True)
    email_address_2 = models.EmailField(blank=True)

    business_hours = models.TextField(blank=True)
    google_maps_embed_url = models.URLField(blank=True)

    contact_form_heading = models.CharField(max_length=160, default="Send A Message")
    contact_form_description = models.TextField(blank=True)

    cta_heading = models.CharField(max_length=160, blank=True)
    cta_description = models.TextField(blank=True)

    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        self.pk = 1
        self.is_active = True
        super().save(*args, **kwargs)

    @classmethod
    def get_solo(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj
