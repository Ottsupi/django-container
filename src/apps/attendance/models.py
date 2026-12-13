from typing import TYPE_CHECKING

from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.main.models import BaseModel

if TYPE_CHECKING:
    from apps.accounts.models import User


class Organization(BaseModel):
    display_name = models.CharField(_("display name"), max_length=128)

    class Meta(BaseModel.Meta):
        verbose_name = _("organization")
        verbose_name_plural = _("organizations")

    def __str__(self):
        return self.display_name


class OrgUnit(BaseModel):
    organization = models.ForeignKey(
        Organization,
        verbose_name=_("organization"),
        on_delete=models.PROTECT,
    )
    display_name = models.CharField(_("display name"), max_length=128)
    location = models.TextField(_("location"))

    class Meta(BaseModel.Meta):
        verbose_name = _("org unit")
        verbose_name_plural = _("org units")

    def __str__(self):
        return self.display_name


class OrgUnitOfficer(BaseModel):
    class Role(models.IntegerChoices):
        ADMIN = 100, _("Admin")
        MANAGER = 200, _("Manager")
        ATTENDANCE_MONITOR = 300, _("Attendance Monitor")

    user: models.ForeignKey[User, User] = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name=_("user"),
        on_delete=models.PROTECT,
    )
    role = models.IntegerField(
        _("role"),
        choices=Role.choices,
    )
    organization = models.ForeignKey(
        Organization,
        verbose_name=_("organization"),
        on_delete=models.PROTECT,
    )
    org_unit = models.ForeignKey(
        OrgUnit,
        verbose_name=_("assigned org unit"),
        on_delete=models.PROTECT,
    )

    def __str__(self):
        return str(self.role)


class Session(BaseModel):
    date = models.DateField(_("date"), auto_now=False, auto_now_add=False)
    organization = models.ForeignKey(
        Organization,
        verbose_name=_("organization"),
        on_delete=models.PROTECT,
    )
    org_unit = models.ForeignKey(
        OrgUnit,
        verbose_name=_("org unit"),
        on_delete=models.PROTECT,
    )

    class Meta(BaseModel.Meta):
        verbose_name = _("session")
        verbose_name_plural = _("sessions")

    def __str__(self):
        return f"{self.date.isoformat()} {self.org_unit.display_name}"


class Member(BaseModel):
    display_name = models.CharField(_("display name"), max_length=64, blank=True)
    first_name = models.CharField(_("first name"), max_length=64)
    middle_name = models.CharField(_("middle name"), max_length=64, blank=True)
    last_name = models.CharField(_("last name"), max_length=64)
    address = models.TextField(_("address"), blank=True)
    contact_number = models.CharField(_("contact number"), max_length=64, blank=True)
    email = models.EmailField(_("email"), max_length=254, blank=True)
    active_org_unit = models.ForeignKey(
        OrgUnit,
        verbose_name=_("active org unit"),
        on_delete=models.PROTECT,
        blank=True,
        null=True,
    )
    organization = models.ForeignKey(
        Organization,
        verbose_name=_("organization"),
        on_delete=models.PROTECT,
    )

    class Meta(BaseModel.Meta):
        verbose_name = _("member")
        verbose_name_plural = _("members")

    def __str__(self):
        if self.display_name:
            return self.display_name
        return f"{self.first_name} {self.last_name}"


class Attendance(BaseModel):
    is_present = models.BooleanField(_("is present"))
    member = models.ForeignKey(
        "attendance.Member",
        verbose_name=_("member"),
        on_delete=models.PROTECT,
    )
    session = models.ForeignKey(
        "attendance.Session",
        verbose_name=_("session"),
        on_delete=models.PROTECT,
    )
    organization = models.ForeignKey(
        Organization,
        verbose_name=_("organization"),
        on_delete=models.PROTECT,
    )
    org_unit = models.ForeignKey(
        OrgUnit,
        verbose_name=_("org unit"),
        on_delete=models.PROTECT,
    )

    class Meta(BaseModel.Meta):
        verbose_name = _("attendance")
        verbose_name_plural = _("attendances")

    def __str__(self):
        return f"{self.session} - {self.member} - {self.is_present}"
