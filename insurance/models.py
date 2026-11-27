
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.utils.crypto import get_random_string
from django.conf import settings


class InsuranceScheme(models.Model):
    CATEGORY_CHOICES = [
        ("health", "Health Insurance"),
        ("life", "Life Insurance"),
        ("vehicle", "Vehicle Insurance"),
        ("agriculture", "Agriculture Insurance"),
        ("property", "Property Insurance"),
        ("travel", "Travel Insurance"),
    ]

    name = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    provider = models.CharField(max_length=200)
    description = models.TextField()
    eligibility = models.TextField(blank=True)
    coverage = models.CharField(max_length=200, blank=True)
    required_documents = models.TextField(blank=True)
    official_url = models.URLField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.name


class SchemeApplication(models.Model):
    STATUS_CHOICES = [
        ("interested", "Interested"),
        ("applied", "Applied"),
        ("under_review", "Under Review"),
        ("approved", "Approved"),
        ("rejected", "Rejected"),
        ("received", "Benefit Received"),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="scheme_applications"
    )

    # New link to the actual scheme record.
    # Nullable so existing applications remain valid.
    scheme = models.ForeignKey(
        InsuranceScheme,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="applications"
    )

    # Retained for compatibility with existing records.
    scheme_name = models.CharField(max_length=255)

    application_id = models.CharField(
        max_length=100,
        unique=True,
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="applied"
    )

    applied_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    approval_date = models.DateField(null=True, blank=True)
    benefit_received_date = models.DateField(null=True, blank=True)

    admin_notes = models.TextField(blank=True)

    class Meta:
        ordering = ["-applied_at"]

    def save(self, *args, **kwargs):
        if self.scheme:
            self.scheme_name = self.scheme.name

        if not self.application_id:
            self.application_id = (
                "IC-" + get_random_string(10).upper()
            )

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user.username} - {self.scheme_name}"


class SchemeView(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="scheme_views"
    )

    scheme = models.ForeignKey(
        InsuranceScheme,
        on_delete=models.CASCADE,
        related_name="views"
    )

    viewed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-viewed_at"]

    def __str__(self):
        username = self.user.username if self.user else "Anonymous"
        return f"{username} viewed {self.scheme.name}"


class ApplicationStatusHistory(models.Model):
    application = models.ForeignKey(
        SchemeApplication,
        on_delete=models.CASCADE,
        related_name="status_history"
    )

    old_status = models.CharField(max_length=20, blank=True)
    new_status = models.CharField(
        max_length=20,
        choices=SchemeApplication.STATUS_CHOICES
    )

    changed_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="application_status_changes"
    )

    note = models.TextField(blank=True)
    changed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-changed_at"]

    def __str__(self):
        return (
            f"{self.application.application_id}: "
            f"{self.old_status} → {self.new_status}"
        )
class UserProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile"
    )

    profile_image = models.ImageField(
        upload_to="profile_images/",
        blank=True,
        null=True
    )

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"