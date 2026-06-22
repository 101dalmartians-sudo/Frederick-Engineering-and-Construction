from django.contrib import messages
from django.contrib.auth import get_user_model, login, logout
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db import transaction
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.crypto import get_random_string

from careers.models import CareerOpportunity, JobApplication
from contact.models import ContactRequest
from projects.models import Project
from quotes.models import QuoteRequest
from services.models import Service
from testimonials.models import Testimonial

from .decorators import dashboard_access_required, founder_required
from .forms import (
    AboutContentForm,
    AdminLoginForm,
    AdminPasswordResetForm,
    AdminProfileDecisionForm,
    AdminRegistrationForm,
    CareerOpportunityForm,
    ContactStatusForm,
    ContactPageContentForm,
    HomepageContentForm,
    MediaAssetForm,
    ProjectForm,
    QuoteStatusForm,
    ServiceForm,
    TestimonialForm,
    WebsiteSettingForm,
)
from .models import AboutContent, AdminProfile, ContactPageContent, HomepageContent, LoginActivity, MediaAsset, WebsiteSetting

User = get_user_model()


def _ip_address(request):
    xff = request.META.get("HTTP_X_FORWARDED_FOR")
    if xff:
        return xff.split(",")[0].strip()
    return request.META.get("REMOTE_ADDR")


def admin_login(request):
    if request.user.is_authenticated:
        profile = getattr(request.user, "admin_profile", None)
        if profile and profile.is_approved:
            return redirect("portal:dashboard")

    form = AdminLoginForm(request, data=request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            user = form.get_user()
            profile = getattr(user, "admin_profile", None)
            if not profile:
                messages.error(request, "This account is not authorized for dashboard access.")
            elif profile.status != AdminProfile.STATUS_APPROVED:
                messages.error(request, f"Account status is {profile.get_status_display()}.")
            else:
                login(request, user)
                if not form.cleaned_data.get("remember_me"):
                    request.session.set_expiry(0)
                LoginActivity.objects.create(
                    user=user,
                    successful=True,
                    ip_address=_ip_address(request),
                    user_agent=request.META.get("HTTP_USER_AGENT", "")[:255],
                )
                return redirect("portal:dashboard")
        else:
            username = request.POST.get("username", "")
            failed_user = User.objects.filter(username=username).first()
            if failed_user:
                LoginActivity.objects.create(
                    user=failed_user,
                    successful=False,
                    ip_address=_ip_address(request),
                    user_agent=request.META.get("HTTP_USER_AGENT", "")[:255],
                )

    return render(
        request,
        "portal/auth/login.html",
        {
            "form": form,
            "max_reached": AdminProfile.objects.count() >= 2,
            "page_title": "Admin Login",
        },
    )


@transaction.atomic
def admin_register(request):
    if AdminProfile.objects.count() >= 2:
        messages.error(request, "Maximum administrator capacity reached.")
        return redirect("portal:admin_login")

    form = AdminRegistrationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        profile_count = AdminProfile.objects.select_for_update().count()
        if profile_count >= 2:
            messages.error(request, "Maximum administrator capacity reached.")
            return redirect("portal:admin_login")

        user = form.save()
        profile = user.admin_profile
        if profile.role == AdminProfile.ROLE_FOUNDER:
            login(request, user)
            messages.success(request, "Founder Administrator account created successfully.")
            return redirect("portal:dashboard")

        messages.success(request, "Operations Administrator request submitted and awaiting Founder approval.")
        return redirect("portal:admin_login")

    return render(
        request,
        "portal/auth/register.html",
        {
            "form": form,
            "max_reached": AdminProfile.objects.count() >= 2,
            "page_title": "Admin Register",
        },
    )


@login_required
def admin_logout(request):
    logout(request)
    return redirect("portal:admin_login")


@dashboard_access_required
def dashboard(request):
    stats = {
        "total_projects": Project.objects.count(),
        "active_services": Service.objects.filter(status=Service.STATUS_ACTIVE).count(),
        "testimonials": Testimonial.objects.filter(status=Testimonial.STATUS_ACTIVE).count(),
        "career_vacancies": CareerOpportunity.objects.filter(status=CareerOpportunity.STATUS_OPEN).count(),
        "contact_requests": ContactRequest.objects.filter(is_archived=False).count(),
        "quote_requests": QuoteRequest.objects.count(),
    }

    recent_activity = LoginActivity.objects.select_related("user")[:10]
    notifications = []
    if AdminProfile.objects.filter(status=AdminProfile.STATUS_PENDING).exists():
        notifications.append("There is a pending Operations Administrator access request.")

    return render(
        request,
        "portal/dashboard.html",
        {
            "stats": stats,
            "recent_activity": recent_activity,
            "notifications": notifications,
            "page_title": "Dashboard",
        },
    )


@dashboard_access_required
def homepage_content(request):
    content = HomepageContent.get_solo()
    form = HomepageContentForm(request.POST or None, request.FILES or None, instance=content)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Homepage content updated successfully.")
        return redirect("portal:homepage_content")

    return render(request, "portal/single_form.html", {"form": form, "title": "Homepage Content"})


@dashboard_access_required
def about_content(request):
    content = AboutContent.get_solo()
    form = AboutContentForm(request.POST or None, instance=content)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "About page content updated successfully.")
        return redirect("portal:about_content")

    return render(request, "portal/single_form.html", {"form": form, "title": "About Content"})


@dashboard_access_required
def contact_page_content(request):
    content = ContactPageContent.get_solo()
    form = ContactPageContentForm(request.POST or None, instance=content)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Contact page content updated successfully.")
        return redirect("portal:contact_page_content")

    return render(request, "portal/contact_page_form.html", {"form": form, "title": "Contact Page"})


@dashboard_access_required
def services_list(request):
    query = request.GET.get("q", "").strip()
    records = Service.objects.all()
    if query:
        records = records.filter(Q(name__icontains=query) | Q(description__icontains=query))
    page_obj = Paginator(records, 10).get_page(request.GET.get("page"))
    return render(request, "portal/services_list.html", {"page_obj": page_obj, "query": query})


@dashboard_access_required
def service_create(request):
    form = ServiceForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Service created successfully.")
        return redirect("portal:services_list")
    return render(request, "portal/entity_form.html", {"form": form, "title": "Add Service"})


@dashboard_access_required
def service_edit(request, pk):
    record = get_object_or_404(Service, pk=pk)
    form = ServiceForm(request.POST or None, request.FILES or None, instance=record)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Service updated successfully.")
        return redirect("portal:services_list")
    return render(request, "portal/entity_form.html", {"form": form, "title": "Edit Service"})


@dashboard_access_required
def service_delete(request, pk):
    record = get_object_or_404(Service, pk=pk)
    if request.method == "POST":
        record.delete()
        messages.success(request, "Service deleted.")
    return redirect("portal:services_list")


@dashboard_access_required
def projects_list(request):
    query = request.GET.get("q", "").strip()
    records = Project.objects.all()
    if query:
        records = records.filter(Q(title__icontains=query) | Q(client__icontains=query) | Q(location__icontains=query))
    page_obj = Paginator(records, 10).get_page(request.GET.get("page"))
    return render(request, "portal/projects_list.html", {"page_obj": page_obj, "query": query})


@dashboard_access_required
def project_create(request):
    form = ProjectForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Project created successfully.")
        return redirect("portal:projects_list")
    return render(request, "portal/entity_form.html", {"form": form, "title": "Add Project"})


@dashboard_access_required
def project_edit(request, pk):
    record = get_object_or_404(Project, pk=pk)
    form = ProjectForm(request.POST or None, request.FILES or None, instance=record)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Project updated successfully.")
        return redirect("portal:projects_list")
    return render(request, "portal/entity_form.html", {"form": form, "title": "Edit Project"})


@dashboard_access_required
def project_delete(request, pk):
    record = get_object_or_404(Project, pk=pk)
    if request.method == "POST":
        record.delete()
        messages.success(request, "Project deleted.")
    return redirect("portal:projects_list")


@dashboard_access_required
def testimonials_list(request):
    query = request.GET.get("q", "").strip()
    records = Testimonial.objects.all()
    if query:
        records = records.filter(Q(client_name__icontains=query) | Q(company__icontains=query) | Q(quote__icontains=query))
    page_obj = Paginator(records, 10).get_page(request.GET.get("page"))
    return render(request, "portal/testimonials_list.html", {"page_obj": page_obj, "query": query})


@dashboard_access_required
def testimonial_create(request):
    form = TestimonialForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Testimonial created successfully.")
        return redirect("portal:testimonials_list")
    return render(request, "portal/entity_form.html", {"form": form, "title": "Add Testimonial"})


@dashboard_access_required
def testimonial_edit(request, pk):
    record = get_object_or_404(Testimonial, pk=pk)
    form = TestimonialForm(request.POST or None, request.FILES or None, instance=record)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Testimonial updated successfully.")
        return redirect("portal:testimonials_list")
    return render(request, "portal/entity_form.html", {"form": form, "title": "Edit Testimonial"})


@dashboard_access_required
def testimonial_delete(request, pk):
    record = get_object_or_404(Testimonial, pk=pk)
    if request.method == "POST":
        record.delete()
        messages.success(request, "Testimonial deleted.")
    return redirect("portal:testimonials_list")


@dashboard_access_required
def careers_list(request):
    query = request.GET.get("q", "").strip()
    records = CareerOpportunity.objects.all()
    if query:
        records = records.filter(Q(title__icontains=query) | Q(department__icontains=query) | Q(location__icontains=query))
    page_obj = Paginator(records, 10).get_page(request.GET.get("page"))
    return render(request, "portal/careers_list.html", {"page_obj": page_obj, "query": query})


@dashboard_access_required
def career_create(request):
    form = CareerOpportunityForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Vacancy created successfully.")
        return redirect("portal:careers_list")
    return render(request, "portal/entity_form.html", {"form": form, "title": "Add Vacancy"})


@dashboard_access_required
def career_edit(request, pk):
    record = get_object_or_404(CareerOpportunity, pk=pk)
    form = CareerOpportunityForm(request.POST or None, instance=record)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Vacancy updated successfully.")
        return redirect("portal:careers_list")
    return render(request, "portal/entity_form.html", {"form": form, "title": "Edit Vacancy"})


@dashboard_access_required
def career_delete(request, pk):
    record = get_object_or_404(CareerOpportunity, pk=pk)
    if request.method == "POST":
        record.delete()
        messages.success(request, "Vacancy deleted.")
    return redirect("portal:careers_list")


@dashboard_access_required
def applications_list(request):
    query = request.GET.get("q", "").strip()
    records = JobApplication.objects.select_related("opportunity").all()
    if query:
        records = records.filter(Q(full_name__icontains=query) | Q(email__icontains=query) | Q(opportunity__title__icontains=query))
    page_obj = Paginator(records, 12).get_page(request.GET.get("page"))
    return render(request, "portal/applications_list.html", {"page_obj": page_obj, "query": query})


@dashboard_access_required
def quotes_list(request):
    query = request.GET.get("q", "").strip()
    records = QuoteRequest.objects.all()
    if query:
        records = records.filter(Q(company_name__icontains=query) | Q(contact_person__icontains=query) | Q(email__icontains=query))

    if request.method == "POST":
        record = get_object_or_404(QuoteRequest, pk=request.POST.get("record_id"))
        form = QuoteStatusForm(request.POST, instance=record)
        if form.is_valid():
            form.save()
            messages.success(request, "Quote status updated.")
            return redirect("portal:quotes_list")

    page_obj = Paginator(records, 12).get_page(request.GET.get("page"))
    return render(request, "portal/quotes_list.html", {"page_obj": page_obj, "query": query, "status_form": QuoteStatusForm()})


@dashboard_access_required
def contacts_list(request):
    query = request.GET.get("q", "").strip()
    records = ContactRequest.objects.all()
    if query:
        records = records.filter(Q(name__icontains=query) | Q(email__icontains=query) | Q(service_required__icontains=query))

    if request.method == "POST":
        record = get_object_or_404(ContactRequest, pk=request.POST.get("record_id"))
        form = ContactStatusForm(request.POST, instance=record)
        if form.is_valid():
            form.save()
            messages.success(request, "Contact request updated.")
            return redirect("portal:contacts_list")

    page_obj = Paginator(records, 12).get_page(request.GET.get("page"))
    return render(request, "portal/contacts_list.html", {"page_obj": page_obj, "query": query, "status_form": ContactStatusForm()})


@dashboard_access_required
def media_library(request):
    query = request.GET.get("q", "").strip()
    form = MediaAssetForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and "upload" in request.POST and form.is_valid():
        obj = form.save(commit=False)
        obj.uploaded_by = request.user
        obj.save()
        messages.success(request, "Media uploaded.")
        return redirect("portal:media_library")

    if request.method == "POST" and "delete" in request.POST:
        obj = get_object_or_404(MediaAsset, pk=request.POST.get("record_id"))
        obj.delete()
        messages.success(request, "Media deleted.")
        return redirect("portal:media_library")

    records = MediaAsset.objects.all()
    if query:
        records = records.filter(Q(name__icontains=query))
    page_obj = Paginator(records, 16).get_page(request.GET.get("page"))
    return render(request, "portal/media_list.html", {"page_obj": page_obj, "query": query, "form": form})


@dashboard_access_required
def site_settings(request):
    settings_obj = WebsiteSetting.get_solo()
    form = WebsiteSettingForm(request.POST or None, instance=settings_obj)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Website settings updated successfully.")
        return redirect("portal:site_settings")

    return render(request, "portal/single_form.html", {"form": form, "title": "Website Settings"})


@founder_required
def users_list(request):
    profiles = AdminProfile.objects.select_related("user", "approved_by").all().order_by("role")
    if request.method == "POST":
        record = get_object_or_404(AdminProfile, pk=request.POST.get("record_id"))
        action = request.POST.get("action")

        if record.role == AdminProfile.ROLE_FOUNDER and action in {"reject", "suspend"}:
            messages.error(request, "Founder Administrator cannot be suspended or rejected.")
            return redirect("portal:users_list")

        if action == "approve":
            record.status = AdminProfile.STATUS_APPROVED
            record.approved_by = request.user
            record.save()
            messages.success(request, "Administrator approved.")
        elif action == "reject":
            record.status = AdminProfile.STATUS_REJECTED
            record.approved_by = request.user
            record.save()
            messages.success(request, "Administrator rejected.")
        elif action == "suspend":
            record.status = AdminProfile.STATUS_SUSPENDED
            record.approved_by = request.user
            record.save()
            messages.success(request, "Administrator suspended.")
        elif action == "reset_password":
            temp_password = get_random_string(12)
            record.user.set_password(temp_password)
            record.user.save(update_fields=["password"])
            record.must_change_password = True
            record.save(update_fields=["must_change_password"])
            messages.success(request, f"Password reset complete. Temporary password: {temp_password}")

        return redirect("portal:users_list")

    return render(request, "portal/users_list.html", {"profiles": profiles, "decision_form": AdminProfileDecisionForm()})


@founder_required
def reset_operations_password(request, pk):
    profile = get_object_or_404(AdminProfile, pk=pk, role=AdminProfile.ROLE_OPERATIONS)
    if request.method == "POST":
        form = AdminPasswordResetForm(profile.user, request.POST)
        if form.is_valid():
            form.save()
            profile.must_change_password = False
            profile.save(update_fields=["must_change_password"])
            messages.success(request, "Operations Administrator password has been updated.")
            return redirect("portal:users_list")
    else:
        form = AdminPasswordResetForm(profile.user)

    return render(request, "portal/entity_form.html", {"form": form, "title": "Reset Operations Password"})
