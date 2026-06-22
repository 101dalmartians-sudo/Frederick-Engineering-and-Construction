from django.db import models


class Service(models.Model):
	STATUS_ACTIVE = "active"
	STATUS_INACTIVE = "inactive"

	STATUS_CHOICES = [
		(STATUS_ACTIVE, "Active"),
		(STATUS_INACTIVE, "Inactive"),
	]

	ENGINEERING = "engineering"
	CONSTRUCTION = "construction"
	FUEL_TRANSPORT = "fuel-transport"
	PROJECT_MANAGEMENT = "project-management"
	CONTRACT_DELIVERIES = "contract-deliveries"

	CATEGORY_CHOICES = [
		(ENGINEERING, "Engineering Services"),
		(CONSTRUCTION, "Construction Services"),
		(FUEL_TRANSPORT, "Fuel Transport"),
		(PROJECT_MANAGEMENT, "Project Management"),
		(CONTRACT_DELIVERIES, "Contract Deliveries"),
	]

	name = models.CharField(max_length=140)
	slug = models.SlugField(unique=True)
	category = models.CharField(max_length=60, choices=CATEGORY_CHOICES)
	short_description = models.CharField(max_length=250)
	description = models.TextField()
	benefits = models.TextField(help_text="Use one benefit per line.")
	icon = models.CharField(max_length=80, blank=True, help_text="Bootstrap icon class, e.g. bi-truck")
	hero_image = models.ImageField(upload_to="services/heroes/", blank=True, null=True)
	image = models.ImageField(upload_to="services/images/", blank=True, null=True)
	display_order = models.PositiveIntegerField(default=0)
	status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_ACTIVE)
	is_featured = models.BooleanField(default=False)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["display_order", "name"]

	def __str__(self):
		return self.name

# Create your models here.
