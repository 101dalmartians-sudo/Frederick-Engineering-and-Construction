from django.db import models


class Testimonial(models.Model):
	STATUS_ACTIVE = "active"
	STATUS_INACTIVE = "inactive"

	STATUS_CHOICES = [
		(STATUS_ACTIVE, "Active"),
		(STATUS_INACTIVE, "Inactive"),
	]

	client_name = models.CharField(max_length=120)
	company = models.CharField(max_length=140)
	position = models.CharField(max_length=120, blank=True)
	photo = models.ImageField(upload_to="testimonials/photos/", blank=True, null=True)
	quote = models.TextField()
	rating = models.PositiveSmallIntegerField(default=5)
	status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_ACTIVE)
	display_order = models.PositiveIntegerField(default=0)
	is_featured = models.BooleanField(default=True)
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ["display_order", "-created_at"]

	def __str__(self):
		return f"{self.client_name} ({self.company})"

# Create your models here.
