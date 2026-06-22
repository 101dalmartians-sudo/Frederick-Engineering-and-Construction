from django.urls import path
from django.contrib.auth import views as auth_views

from . import views

app_name = "portal"

urlpatterns = [
    path("admin-login/", views.admin_login, name="admin_login"),
    path("admin-register/", views.admin_register, name="admin_register"),
    path("admin-password-reset/", auth_views.PasswordResetView.as_view(template_name="portal/auth/password_reset_form.html"), name="password_reset"),
    path("admin-password-reset/done/", auth_views.PasswordResetDoneView.as_view(template_name="portal/auth/password_reset_done.html"), name="password_reset_done"),
    path("admin-password-reset-confirm/<uidb64>/<token>/", auth_views.PasswordResetConfirmView.as_view(template_name="portal/auth/password_reset_confirm.html"), name="password_reset_confirm"),
    path("admin-password-reset-complete/", auth_views.PasswordResetCompleteView.as_view(template_name="portal/auth/password_reset_complete.html"), name="password_reset_complete"),
    path("logout/", views.admin_logout, name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),

    path("dashboard/homepage/", views.homepage_content, name="homepage_content"),
    path("dashboard/about/", views.about_content, name="about_content"),
    path("dashboard/contact-page/", views.contact_page_content, name="contact_page_content"),

    path("dashboard/services/", views.services_list, name="services_list"),
    path("dashboard/services/add/", views.service_create, name="service_add"),
    path("dashboard/services/<int:pk>/edit/", views.service_edit, name="service_edit"),
    path("dashboard/services/<int:pk>/delete/", views.service_delete, name="service_delete"),

    path("dashboard/projects/", views.projects_list, name="projects_list"),
    path("dashboard/projects/add/", views.project_create, name="project_add"),
    path("dashboard/projects/<int:pk>/edit/", views.project_edit, name="project_edit"),
    path("dashboard/projects/<int:pk>/delete/", views.project_delete, name="project_delete"),

    path("dashboard/testimonials/", views.testimonials_list, name="testimonials_list"),
    path("dashboard/testimonials/add/", views.testimonial_create, name="testimonial_add"),
    path("dashboard/testimonials/<int:pk>/edit/", views.testimonial_edit, name="testimonial_edit"),
    path("dashboard/testimonials/<int:pk>/delete/", views.testimonial_delete, name="testimonial_delete"),

    path("dashboard/careers/", views.careers_list, name="careers_list"),
    path("dashboard/careers/add/", views.career_create, name="career_add"),
    path("dashboard/careers/<int:pk>/edit/", views.career_edit, name="career_edit"),
    path("dashboard/careers/<int:pk>/delete/", views.career_delete, name="career_delete"),

    path("dashboard/careers/applications/", views.applications_list, name="applications_list"),
    path("dashboard/quotes/", views.quotes_list, name="quotes_list"),
    path("dashboard/contacts/", views.contacts_list, name="contacts_list"),
    path("dashboard/media/", views.media_library, name="media_library"),
    path("dashboard/settings/", views.site_settings, name="site_settings"),

    path("dashboard/users/", views.users_list, name="users_list"),
    path("dashboard/users/<int:pk>/reset-password/", views.reset_operations_password, name="reset_operations_password"),
]
