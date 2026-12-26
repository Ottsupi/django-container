from django.forms import ModelForm

from . import models


class ProfileSetupForm(ModelForm):
    class Meta:
        model = models.Profile
        fields = (
            "username",
            "display_name",
            "first_name",
            "last_name",
        )
