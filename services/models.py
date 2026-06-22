from django.db import models


class Service(models.Model):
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
	hero_image = models.ImageField(upload_to="services/heroes/", blank=True, null=True)
	is_featured = models.BooleanField(default=False)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["name"]

	def __str__(self):
		return self.name

# Create your models here.
