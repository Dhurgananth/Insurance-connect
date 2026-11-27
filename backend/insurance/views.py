from django.contrib import messages
from django.contrib.auth import (
    authenticate,
    login,
    logout,
    get_user_model,
)
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Q
from django.http import Http404
from django.shortcuts import render, redirect, get_object_or_404

from .models import InsuranceScheme
from .forms import InsuranceSchemeForm
from .models import UserProfile
from .forms import ProfileImageForm,UserAccountForm
from .models import UserProfile
from django.core.paginator import Paginator

User = get_user_model()


# -------------------------------
# LOGIN PAGE
# -------------------------------
def login_page(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")

        if not email or not password:
            messages.error(
                request,
                "Please enter your email and password."
            )
            return render(request, "login.html")

        try:
            user = User.objects.get(email__iexact=email)
        except User.DoesNotExist:
            messages.error(
                request,
                "No account found with this email."
            )
            return render(request, "login.html")

        authenticated_user = authenticate(
            request,
            username=user.get_username(),
            password=password,
        )

        if authenticated_user is not None:
            login(request, authenticated_user)
            return redirect("dashboard")

        messages.error(request, "Incorrect password.")

    return render(request, "login.html")


# -------------------------------
# REGISTER PAGE
# -------------------------------
def register_page(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        full_name = request.POST.get("fullname", "").strip()
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")
        confirm_password = request.POST.get("confirmPassword", "")

        if not full_name or not email or not password or not confirm_password:
            messages.error(
                request,
                "Please complete all required fields."
            )
            return render(request, "register.html")

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return render(request, "register.html")

        if len(password) < 8:
            messages.error(
                request,
                "Password must be at least 8 characters."
            )
            return render(request, "register.html")

        if User.objects.filter(email__iexact=email).exists():
            messages.error(
                request,
                "This email is already registered."
            )
            return render(request, "register.html")

        name_parts = full_name.split(maxsplit=1)

        first_name = name_parts[0]
        last_name = name_parts[1] if len(name_parts) > 1 else ""

        User.objects.create_user(
           username=email,
           email=email,
           password=password,
           first_name=first_name,
           last_name=last_name,
)
        messages.success(
            request,
            "Account created successfully. Please log in."
        )
        return redirect("login")

    return render(request, "register.html")


# -------------------------------
# DASHBOARD
# -------------------------------

# -------------------------------
# DASHBOARD WITH PAGINATION
# -------------------------------
from django.core.paginator import Paginator

@login_required(login_url="login")
def dashboard(request):

    schemes = InsuranceScheme.objects.all().order_by("id")

    # Pagination implementation
    paginator = Paginator(schemes, 6)

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)

    context = {
        "user": request.user,
        "schemes": page_obj,
        "page_obj": page_obj,
    }

    return render(request, "dashboard.html", context)
# -------------------------------
# USER PROFILE
# -------------------------------
@login_required(login_url="login")
def profile(request):

    user_profile, created = UserProfile.objects.get_or_create(
        user=request.user
    )

    if request.method == "POST":

        action = request.POST.get("action")

        # UPDATE FIRST AND LAST NAME
        if action == "update_account":

            account_form = UserAccountForm(
                request.POST,
                instance=request.user
            )

            image_form = ProfileImageForm(
                instance=user_profile
            )

            if account_form.is_valid():

                account_form.save()

                messages.success(
                    request,
                    "Your account information has been updated successfully."
                )

                return redirect("profile")

        # REMOVE PROFILE IMAGE
        elif action == "delete":

            if user_profile.profile_image:
                user_profile.profile_image.delete(save=False)
                user_profile.profile_image = None
                user_profile.save()

                messages.success(
                    request,
                    "Profile picture removed successfully."
                )

            return redirect("profile")

        # UPLOAD PROFILE IMAGE
        elif action == "upload_image":

            account_form = UserAccountForm(
                instance=request.user
            )

            old_image = user_profile.profile_image

            image_form = ProfileImageForm(
                request.POST,
                request.FILES,
                instance=user_profile
            )

            if image_form.is_valid():

                updated_profile = image_form.save()

                if old_image and old_image != updated_profile.profile_image:
                    old_image.delete(save=False)

                messages.success(
                    request,
                    "Profile picture updated successfully."
                )

                return redirect("profile")

    else:

        account_form = UserAccountForm(
            instance=request.user
        )

        image_form = ProfileImageForm(
            instance=user_profile
        )

    return render(
        request,
        "profile.html",
        {
            "user": request.user,
            "user_profile": user_profile,
            "form": image_form,
            "account_form": account_form,
        }
    )



# -------------------------------
# LEARNING PAGE
# -------------------------------
@login_required(login_url="login")
def learn(request):
    return render(request, "learn.html")


# -------------------------------
# UPDATES PAGE
# -------------------------------
@login_required(login_url="login")
def updates(request):
    return render(request, "updates.html")


# -------------------------------
# FRAUD AWARENESS PAGE
# -------------------------------
@login_required(login_url="login")
def fraud_awareness(request):
    return render(request, "fraud_awareness.html")


# -------------------------------
# INSURANCE CATEGORY PAGE
# -------------------------------
@login_required(login_url="login")
def insurance_category(request, category):
    categories = {
        "health": "Health Insurance",
        "life": "Life Insurance",
        "vehicle": "Vehicle Insurance",
        "agriculture": "Agriculture Insurance",
        "property": "Property Insurance",
        "travel": "Travel Insurance",
    }

    category = category.lower()

    if category not in categories:
        raise Http404("Insurance category not found.")

    schemes = InsuranceScheme.objects.filter(category=category)

    context = {
        "category": category,
        "category_name": categories[category],
        "schemes": schemes,
    }

    return render(
        request,
        "insurance_category.html",
        context,
    )


# -------------------------------
# CRUD: LIST / READ SCHEMES
# STAFF USERS ONLY
# -------------------------------
@login_required(login_url="login")
@staff_member_required(login_url="login")
def insurance_list(request):
    schemes = InsuranceScheme.objects.all()

    search = request.GET.get("q", "").strip()
    category = request.GET.get("category", "").strip()

    if search:
        schemes = schemes.filter(
            Q(name__icontains=search)
            | Q(provider__icontains=search)
            | Q(description__icontains=search)
        )

    valid_categories = dict(InsuranceScheme.CATEGORY_CHOICES)

    if category in valid_categories:
        schemes = schemes.filter(category=category)
    else:
        category = ""

    context = {
        "schemes": schemes,
        "search": search,
        "selected_category": category,
        "categories": InsuranceScheme.CATEGORY_CHOICES,
    }

    return render(
        request,
        "insurance/insurance_list.html",
        context,
    )


# -------------------------------
# CRUD: CREATE SCHEME
# STAFF USERS ONLY
# -------------------------------
@login_required(login_url="login")
@staff_member_required(login_url="login")
def insurance_create(request):
    if request.method == "POST":
        form = InsuranceSchemeForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Insurance scheme added successfully."
            )
            return redirect("insurance_list")
    else:
        form = InsuranceSchemeForm()

    return render(
        request,
        "insurance/insurance_form.html",
        {
            "form": form,
            "title": "Add Insurance Scheme",
        },
    )


# -------------------------------
# CRUD: UPDATE SCHEME
# STAFF USERS ONLY
# -------------------------------
@login_required(login_url="login")
@staff_member_required(login_url="login")
def insurance_update(request, pk):
    scheme = get_object_or_404(InsuranceScheme, pk=pk)

    if request.method == "POST":
        form = InsuranceSchemeForm(
            request.POST,
            instance=scheme,
        )

        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Insurance scheme updated successfully."
            )
            return redirect("insurance_list")
    else:
        form = InsuranceSchemeForm(instance=scheme)

    return render(
        request,
        "insurance/insurance_form.html",
        {
            "form": form,
            "title": "Edit Insurance Scheme",
            "scheme": scheme,
        },
    )


# -------------------------------
# CRUD: DELETE SCHEME
# STAFF USERS ONLY
# -------------------------------
@login_required(login_url="login")
@staff_member_required(login_url="login")
def insurance_delete(request, pk):
    scheme = get_object_or_404(InsuranceScheme, pk=pk)

    if request.method == "POST":
        scheme.delete()
        messages.success(
            request,
            "Insurance scheme deleted successfully."
        )
        return redirect("insurance_list")

    return render(
        request,
        "insurance/insurance_confirm_delete.html",
        {"scheme": scheme},
    )


# -------------------------------
# LOGOUT
# -------------------------------
@login_required(login_url="login")
def logout_user(request):
    logout(request)
    messages.success(
        request,
        "You have been logged out successfully."
    )
    return redirect("login")


# -------------------------------
# REGISTERED USERS PAGE
# STAFF USERS ONLY
# -------------------------------
@login_required(login_url="login")
@staff_member_required(login_url="login")
def registered_users(request):
    users = User.objects.all().order_by("-date_joined")

    context = {
        "users": users,
        "total_users": users.count(),
        "active_users": users.filter(is_active=True).count(),
    }

    return render(
        request,
        "register_users.html",
        context,
    )



from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.core.paginator import Paginator
from django.db import transaction
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .models import (
    InsuranceScheme,
    SchemeApplication,
    SchemeView,
    ApplicationStatusHistory,
)


def staff_required(view_func):
    return user_passes_test(
        lambda user: user.is_authenticated and user.is_staff
    )(view_func)


@login_required
def apply_scheme(request, scheme_id):
    if request.method != "POST":
        return redirect("dashboard")

    scheme = get_object_or_404(
        InsuranceScheme,
        pk=scheme_id
    )

    # Avoid creating duplicate applications for the same user and scheme.
    application, created = SchemeApplication.objects.get_or_create(
        user=request.user,
        scheme=scheme,
        defaults={
            "scheme_name": scheme.name,
            "status": "applied",
        }
    )

    if created:
        ApplicationStatusHistory.objects.create(
            application=application,
            old_status="",
            new_status="applied",
            changed_by=request.user,
            note="Application submitted by user."
        )
        messages.success(
            request,
            f"Your application for {scheme.name} was recorded."
        )
    else:
        messages.info(
            request,
            "You have already submitted an application for this scheme."
        )

    return redirect("my_applications")


@login_required
def my_applications(request):
    applications = (
        SchemeApplication.objects
        .filter(user=request.user)
        .select_related("scheme")
        .prefetch_related("status_history")
    )

    return render(
        request,
        "my_applications.html",
        {"applications": applications}
    )


@login_required
def track_scheme_view(request, scheme_id):
    scheme = get_object_or_404(
        InsuranceScheme,
        pk=scheme_id
    )

    # Only log authenticated users.
    SchemeView.objects.create(
        user=request.user,
        scheme=scheme
    )

    return scheme


@staff_required
def registered_users(request):
    users = User.objects.annotate(
        application_count=Count(
            "scheme_applications",
            distinct=True
        ),
        scheme_view_count=Count(
            "scheme_views",
            distinct=True
        )
    ).order_by("-date_joined")

    search = request.GET.get("q", "").strip()
    status = request.GET.get("status", "").strip()

    if search:
        users = users.filter(
            Q(username__icontains=search)
            | Q(email__icontains=search)
            | Q(first_name__icontains=search)
            | Q(last_name__icontains=search)
        )

    if status == "active":
        users = users.filter(is_active=True)
    elif status == "inactive":
        users = users.filter(is_active=False)

    paginator = Paginator(users, 15)
    page_obj = paginator.get_page(request.GET.get("page"))

    context = {
        "page_obj": page_obj,
        "total_users": User.objects.count(),
        "active_users": User.objects.filter(is_active=True).count(),
        "total_applications": SchemeApplication.objects.count(),
        "total_scheme_views": SchemeView.objects.count(),
        "approved_applications": SchemeApplication.objects.filter(
            status="approved"
        ).count(),
        "received_benefits": SchemeApplication.objects.filter(
            status="received"
        ).count(),
        "search": search,
        "selected_status": status,
    }

    return render(request, "registered_users.html", context)


@staff_required
def user_details(request, user_id):
    selected_user = get_object_or_404(User, pk=user_id)

    applications = (
        SchemeApplication.objects
        .filter(user=selected_user)
        .select_related("scheme")
        .prefetch_related("status_history")
    )

    scheme_views = (
        SchemeView.objects
        .filter(user=selected_user)
        .select_related("scheme")
    )

    context = {
        "selected_user": selected_user,
        "applications": applications,
        "scheme_views": scheme_views,
        "application_count": applications.count(),
        "view_count": scheme_views.count(),
    }

    return render(
        request,
        "user_details.html",
        context
    )


@staff_required
def update_application_status(request, application_id):
    if request.method != "POST":
        return redirect("registered_users")

    application = get_object_or_404(
        SchemeApplication,
        pk=application_id
    )

    new_status = request.POST.get("status")
    valid_statuses = dict(SchemeApplication.STATUS_CHOICES)

    if new_status not in valid_statuses:
        messages.error(request, "Invalid application status.")
        return redirect(
            "user_details",
            user_id=application.user_id
        )

    note = request.POST.get("admin_notes", "").strip()
    old_status = application.status

    with transaction.atomic():
        application.status = new_status

        if new_status == "approved" and not application.approval_date:
            application.approval_date = timezone.localdate()

        if new_status == "received" and not application.benefit_received_date:
            application.benefit_received_date = timezone.localdate()

        application.admin_notes = note
        application.save()

        if old_status != new_status or note:
            ApplicationStatusHistory.objects.create(
                application=application,
                old_status=old_status,
                new_status=new_status,
                changed_by=request.user,
                note=note
            )

    messages.success(request, "Application record updated.")

    return redirect(
        "user_details",
        user_id=application.user_id
    )

