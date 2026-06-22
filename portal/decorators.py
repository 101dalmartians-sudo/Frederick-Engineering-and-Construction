from functools import wraps

from django.contrib import messages
from django.shortcuts import redirect

from .models import AdminProfile


def dashboard_access_required(view_func):
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect("portal:admin_login")

        profile = getattr(request.user, "admin_profile", None)
        if not profile or profile.status != AdminProfile.STATUS_APPROVED:
            messages.error(request, "You do not have access to the management dashboard.")
            return redirect("portal:admin_login")

        return view_func(request, *args, **kwargs)

    return _wrapped


def founder_required(view_func):
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect("portal:admin_login")

        profile = getattr(request.user, "admin_profile", None)
        if not profile or profile.role != AdminProfile.ROLE_FOUNDER or profile.status != AdminProfile.STATUS_APPROVED:
            messages.error(request, "Founder Administrator access is required.")
            return redirect("portal:dashboard")

        return view_func(request, *args, **kwargs)

    return _wrapped
