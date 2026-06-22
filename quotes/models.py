from django.db import models


class QuoteRequest(models.Model):
	STATUS_NEW = "new"
	STATUS_IN_PROGRESS = "in-progress"
	STATUS_QUOTED = "quoted"
	STATUS_WON = "won"
	STATUS_LOST = "lost"

	STATUS_CHOICES = [
		(STATUS_NEW, "New"),
		(STATUS_IN_PROGRESS, "In Progress"),
		(STATUS_QUOTED, "Quoted"),
		(STATUS_WON, "Won"),
		(STATUS_LOST, "Lost"),
	]

	SERVICE_CHOICES = [
		("engineering", "Engineering Services"),
		("construction", "Construction Services"),
		("fuel-transport", "Fuel Transport"),
		("project-management", "Project Management"),
		("contract-deliveries", "Contract Deliveries"),
	]

	BUDGET_CHOICES = [
		("below-100k", "Below USD 100,000"),
		("100k-500k", "USD 100,000 - USD 500,000"),
		("500k-2m", "USD 500,000 - USD 2,000,000"),
		("above-2m", "Above USD 2,000,000"),
	]

	company_name = models.CharField(max_length=160)
	contact_person = models.CharField(max_length=140)
	phone = models.CharField(max_length=30)
	email = models.EmailField()
	service_type = models.CharField(max_length=40, choices=SERVICE_CHOICES)
	project_description = models.TextField()
	budget_range = models.CharField(max_length=30, choices=BUDGET_CHOICES)
	location = models.CharField(max_length=140)
	attachment = models.FileField(upload_to="quotes/attachments/", blank=True, null=True)
	status = models.CharField(max_length=30, choices=STATUS_CHOICES, default=STATUS_NEW)
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ["-created_at"]

	def __str__(self):
		return f"{self.company_name} - {self.contact_person}"

# Create your models here.
