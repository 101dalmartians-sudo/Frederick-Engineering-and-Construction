from django.db import models


class Testimonial(models.Model):
	client_name = models.CharField(max_length=120)
	company = models.CharField(max_length=140)
	quote = models.TextField()
	rating = models.PositiveSmallIntegerField(default=5)
	is_featured = models.BooleanField(default=True)
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ["-created_at"]

	def __str__(self):
		return f"{self.client_name} ({self.company})"

# Create your models here.
