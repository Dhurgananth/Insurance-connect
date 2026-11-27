
from django.contrib import admin
from django.urls import path
from insurance import views

from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    # Django Admin
    path("admin/", admin.site.urls),

    # Home, Login and Registration
    path("", views.login_page, name="home"),
    path("login/", views.login_page, name="login"),
    path("register/", views.register_page, name="register"),

    # Dashboard, Profile and Logout
    path("dashboard/", views.dashboard, name="dashboard"),
    path("profile/", views.profile, name="profile"),
    path("logout/", views.logout_user, name="logout"),

    # Insurance Education
    path("learn/", views.learn, name="learn"),
    path("updates/", views.updates, name="updates"),
    path(
        "insurance/<str:category>/",
        views.insurance_category,
        name="insurance_category",
    ),
    path("fraud-awareness/", views.fraud_awareness, name="fraud_awareness"),

    # Registered Users (Staff Only)
    path("registered-users/", views.registered_users, name="registered_users"),
    path("admin/users/<int:user_id>/", views.user_details, name="user_details"),

    # Insurance Scheme CRUD
    path("schemes/manage/", views.insurance_list, name="insurance_list"),
    path("schemes/add/", views.insurance_create, name="insurance_create"),
    path("schemes/<int:pk>/edit/", views.insurance_update, name="insurance_update"),
    path("schemes/<int:pk>/delete/", views.insurance_delete, name="insurance_delete"),

    # Scheme Applications
    path("schemes/<int:scheme_id>/apply/", views.apply_scheme, name="apply_scheme"),
    path("my-applications/", views.my_applications, name="my_applications"),
    path(
        "admin/applications/<int:application_id>/update/",
        views.update_application_status,
        name="update_application_status",
    ),
]


# Media files during local development
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
