from django.urls import path

from . import views

app_name = "careers"

urlpatterns = [
    path("", views.career_list, name="list"),
    path("<int:pk>/apply/", views.apply_job, name="apply"),
]
