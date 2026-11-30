from django.forms import ModelForm

from . import models


class OrgUnitForm(ModelForm):
    class Meta:
        model = models.OrgUnit
        fields = ("display_name", "location")
