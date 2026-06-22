from django.db import models


class CareerOpportunity(models.Model):
	STATUS_OPEN = "open"
	STATUS_CLOSED = "closed"

	STATUS_CHOICES = [
		(STATUS_OPEN, "Open"),
		(STATUS_CLOSED, "Closed"),
	]

	title = models.CharField(max_length=140)
	department = models.CharField(max_length=120)
	location = models.CharField(max_length=120)
	employment_type = models.CharField(max_length=80, default="Full Time")
	description = models.TextField()
	requirements = models.TextField(help_text="Use one requirement per line.")
	closing_date = models.DateField(blank=True, null=True)
	status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_OPEN)
	display_order = models.PositiveIntegerField(default=0)
	is_active = models.BooleanField(default=True)
	posted_on = models.DateField(auto_now_add=True)

	class Meta:
		ordering = ["display_order", "-posted_on", "title"]

	def save(self, *args, **kwargs):
		self.is_active = self.status == self.STATUS_OPEN
		super().save(*args, **kwargs)

	def __str__(self):
		return self.title


class JobApplication(models.Model):
	STATUS_NEW = "new"
	STATUS_REVIEWED = "reviewed"
	STATUS_SHORTLISTED = "shortlisted"
	STATUS_REJECTED = "rejected"

	STATUS_CHOICES = [
		(STATUS_NEW, "New"),
		(STATUS_REVIEWED, "Reviewed"),
		(STATUS_SHORTLISTED, "Shortlisted"),
		(STATUS_REJECTED, "Rejected"),
	]

	opportunity = models.ForeignKey(CareerOpportunity, related_name="applications", on_delete=models.CASCADE)
	full_name = models.CharField(max_length=140)
	email = models.EmailField()
	phone = models.CharField(max_length=30)
	cover_letter = models.TextField()
	cv = models.FileField(upload_to="careers/cv/")
	certifications = models.FileField(upload_to="careers/certifications/", blank=True, null=True)
	status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_NEW)
	submitted_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ["-submitted_at"]

	def __str__(self):
		return f"{self.full_name} - {self.opportunity.title}"

# Create your models here.
