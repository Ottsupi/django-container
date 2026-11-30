from django.forms import ModelForm

from . import models


class OrgUnitForm(ModelForm):
    class Meta:
        model = models.OrgUnit
        fields = ("display_name", "location")


class MemberForm(ModelForm):
    class Meta:
        model = models.Member
        fields = (
            "display_name",
            "first_name",
            "middle_name",
            "last_name",
            "address",
            "contact_number",
            "email",
            "active_org_unit",
        )
