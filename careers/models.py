from django.db import models


class CareerOpportunity(models.Model):
	title = models.CharField(max_length=140)
	department = models.CharField(max_length=120)
	location = models.CharField(max_length=120)
	employment_type = models.CharField(max_length=80, default="Full Time")
	description = models.TextField()
	requirements = models.TextField(help_text="Use one requirement per line.")
	is_active = models.BooleanField(default=True)
	posted_on = models.DateField(auto_now_add=True)

	class Meta:
		ordering = ["-posted_on", "title"]

	def __str__(self):
		return self.title


class JobApplication(models.Model):
	opportunity = models.ForeignKey(CareerOpportunity, related_name="applications", on_delete=models.CASCADE)
	full_name = models.CharField(max_length=140)
	email = models.EmailField()
	phone = models.CharField(max_length=30)
	cover_letter = models.TextField()
	cv = models.FileField(upload_to="careers/cv/")
	certifications = models.FileField(upload_to="careers/certifications/", blank=True, null=True)
	submitted_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ["-submitted_at"]

	def __str__(self):
		return f"{self.full_name} - {self.opportunity.title}"

# Create your models here.
