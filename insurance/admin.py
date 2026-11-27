
from django.contrib import admin
from django.contrib.auth.models import User

from .models import (
    InsuranceScheme,
    SchemeApplication,
    SchemeView,
    ApplicationStatusHistory,
)


# 1. Insurance Scheme CRUD
@admin.register(InsuranceScheme)
class InsuranceSchemeAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "category",
        "provider",
        "created_at",
    )
    list_filter = ("category", "provider")
    search_fields = ("name", "provider", "description")
    ordering = ("-created_at",)


# 2. Scheme Application CRUD
@admin.register(SchemeApplication)
class SchemeApplicationAdmin(admin.ModelAdmin):
    list_display = (
        "application_id",
        "user",
        "scheme_name",
        "status",
        "applied_at",
    )
    list_filter = ("status", "applied_at")
    search_fields = (
        "application_id",
        "user__username",
        "scheme_name",
    )
    readonly_fields = (
        "application_id",
        "applied_at",
        "updated_at",
    )
    ordering = ("-applied_at",)


# 3. Scheme View records
@admin.register(SchemeView)
class SchemeViewAdmin(admin.ModelAdmin):
    list_display = ("user", "scheme", "viewed_at")
    list_filter = ("viewed_at",)
    search_fields = ("user__username", "scheme__name")
    readonly_fields = ("viewed_at",)


# 4. Application Status History
@admin.register(ApplicationStatusHistory)
class ApplicationStatusHistoryAdmin(admin.ModelAdmin):
    list_display = (
        "application",
        "old_status",
        "new_status",
        "changed_by",
        "changed_at",
    )
    list_filter = ("new_status", "changed_at")
    search_fields = ("application__application_id",)
    readonly_fields = ("changed_at",)


# 5. Registered User CRUD
# User is already registered by Django, so unregister it first.
admin.site.unregister(User)


@admin.register(User)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "username",
        "email",
        "first_name",
        "is_staff",
        "is_active",
    )
    list_filter = ("is_staff", "is_active")
    search_fields = ("username", "email", "first_name")
    ordering = ("-id",)
