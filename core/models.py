from django.db import models
from django.utils.text import slugify


class TeamMember(models.Model):
	full_name = models.CharField(max_length=120)
	role = models.CharField(max_length=120)
	bio = models.TextField(blank=True)
	photo = models.ImageField(upload_to="team/", blank=True, null=True)
	linkedin_url = models.URLField(blank=True)
	display_order = models.PositiveIntegerField(default=0)

	class Meta:
		ordering = ["display_order", "full_name"]

	def __str__(self):
		return self.full_name


class TimelineEvent(models.Model):
	year = models.CharField(max_length=20)
	title = models.CharField(max_length=120)
	description = models.TextField()
	display_order = models.PositiveIntegerField(default=0)

	class Meta:
		ordering = ["display_order", "year"]

	def __str__(self):
		return f"{self.year} - {self.title}"


class ClientLogo(models.Model):
	name = models.CharField(max_length=120)
	logo = models.ImageField(upload_to="clients/")
	website = models.URLField(blank=True)
	display_order = models.PositiveIntegerField(default=0)

	class Meta:
		ordering = ["display_order", "name"]

	def __str__(self):
		return self.name


class ContentBlock(models.Model):
	key = models.SlugField(unique=True)
	title = models.CharField(max_length=120)
	content = models.TextField()
	updated_at = models.DateTimeField(auto_now=True)

	def save(self, *args, **kwargs):
		if not self.key:
			self.key = slugify(self.title)
		super().save(*args, **kwargs)

	def __str__(self):
		return self.title
