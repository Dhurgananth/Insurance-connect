
from django import forms
from PIL import Image

from .models import InsuranceScheme, UserProfile


class InsuranceSchemeForm(forms.ModelForm):
    class Meta:
        model = InsuranceScheme
        fields = [
            "name",
            "category",
            "provider",
            "description",
            "eligibility",
            "coverage",
            "required_documents",
            "official_url",
        ]

        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
            "eligibility": forms.Textarea(attrs={"rows": 3}),
            "required_documents": forms.Textarea(attrs={"rows": 3}),
            "official_url": forms.URLInput(
                attrs={"placeholder": "https://example.com"}
            ),
        }


class ProfileImageForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ["profile_image"]

    def clean_profile_image(self):
        image = self.cleaned_data.get("profile_image")

        if not image:
            return image

        # Maximum file size: 2 MB
        if image.size > 2 * 1024 * 1024:
            raise forms.ValidationError(
                "Image size must not exceed 2 MB."
            )

        try:
            img = Image.open(image)
            img.verify()

            image.seek(0)
            img = Image.open(image)

            if img.format not in ["JPEG", "PNG", "WEBP"]:
                raise forms.ValidationError(
                    "Only JPG, PNG and WEBP images are allowed."
                )

            width, height = img.size

            if width < 100 or height < 100:
                raise forms.ValidationError(
                    "Image dimensions must be at least 100 × 100 pixels."
                )

            if width > 2000 or height > 2000:
                raise forms.ValidationError(
                    "Image dimensions must not exceed 2000 × 2000 pixels."
                )

        except forms.ValidationError:
            raise

        except Exception:
            raise forms.ValidationError(
                "Please upload a valid image file."
            )

        finally:
            image.seek(0)

        return image

from django import forms
from django.contrib.auth import get_user_model

User = get_user_model()


class UserAccountForm(forms.ModelForm):

    class Meta:
        model = User
        fields = ["first_name", "last_name"]

        widgets = {
            "first_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter your first name"
            }),
            "last_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter your last name"
            }),
        }
