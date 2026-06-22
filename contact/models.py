from django.db import models


class ContactRequest(models.Model):
	STATUS_NEW = "new"
	STATUS_IN_PROGRESS = "in-progress"
	STATUS_RESOLVED = "resolved"
	STATUS_ARCHIVED = "archived"

	STATUS_CHOICES = [
		(STATUS_NEW, "New"),
		(STATUS_IN_PROGRESS, "In Progress"),
		(STATUS_RESOLVED, "Resolved"),
		(STATUS_ARCHIVED, "Archived"),
	]

	name = models.CharField(max_length=120)
	company = models.CharField(max_length=140, blank=True)
	email = models.EmailField()
	phone = models.CharField(max_length=30)
	service_required = models.CharField(max_length=140)
	message = models.TextField()
	status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_NEW)
	created_at = models.DateTimeField(auto_now_add=True)
	is_resolved = models.BooleanField(default=False)
	is_archived = models.BooleanField(default=False)

	class Meta:
		ordering = ["-created_at"]

	def __str__(self):
		return f"{self.name} - {self.service_required}"

# Create your models here.
