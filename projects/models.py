from django.db import models


class Project(models.Model):
	STATUS_PLANNED = "planned"
	STATUS_IN_PROGRESS = "in-progress"
	STATUS_COMPLETED = "completed"

	STATUS_CHOICES = [
		(STATUS_PLANNED, "Planned"),
		(STATUS_IN_PROGRESS, "In Progress"),
		(STATUS_COMPLETED, "Completed"),
	]

	ENGINEERING = "engineering"
	CONSTRUCTION = "construction"
	FUEL_TRANSPORT = "fuel-transport"
	INFRASTRUCTURE = "infrastructure"

	CATEGORY_CHOICES = [
		(ENGINEERING, "Engineering"),
		(CONSTRUCTION, "Construction"),
		(FUEL_TRANSPORT, "Fuel Transport"),
		(INFRASTRUCTURE, "Infrastructure"),
	]

	title = models.CharField(max_length=180)
	slug = models.SlugField(unique=True)
	category = models.CharField(max_length=40, choices=CATEGORY_CHOICES)
	project_category = models.CharField(max_length=120, blank=True)
	location = models.CharField(max_length=140)
	client = models.CharField(max_length=160)
	completion_date = models.DateField()
	short_description = models.CharField(max_length=260)
	description = models.TextField(blank=True)
	scope_of_work = models.TextField()
	outcomes = models.TextField()
	challenges = models.TextField(blank=True)
	cover_image = models.ImageField(upload_to="projects/covers/")
	project_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_COMPLETED)
	is_featured = models.BooleanField(default=False)
	display_order = models.PositiveIntegerField(default=0)
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ["display_order", "-completion_date", "title"]

	def __str__(self):
		return self.title


class ProjectImage(models.Model):
	project = models.ForeignKey(Project, related_name="gallery", on_delete=models.CASCADE)
	image = models.ImageField(upload_to="projects/gallery/")
	caption = models.CharField(max_length=180, blank=True)
	display_order = models.PositiveIntegerField(default=0)

	class Meta:
		ordering = ["display_order", "id"]

	def __str__(self):
		return f"{self.project.title} image"

# Create your models here.
