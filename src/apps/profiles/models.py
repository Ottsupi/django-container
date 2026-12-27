from typing import TYPE_CHECKING

from django.conf import settings
from django.db import models
from django.urls import reverse
from django.utils.translation import gettext_lazy as _

from apps.main.models import BaseModel

if TYPE_CHECKING:
    from apps.accounts.models import User


class Profile(BaseModel):
    user: models.ForeignKey[User, User] = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        verbose_name=_("user"),
        on_delete=models.PROTECT,
    )
    username = models.CharField(
        _("username"),
        max_length=64,
        unique=True,
    )
    display_name = models.CharField(
        _("display name"),
        max_length=64,
        blank=True,
    )
    first_name = models.CharField(
        _("first name"),
        max_length=64,
        blank=True,
    )
    last_name = models.CharField(
        _("last name"),
        max_length=64,
        blank=True,
    )
    date_of_birth = models.DateField(
        _("date of birth"),
        auto_now=False,
        auto_now_add=False,
        blank=True,
        null=True,
    )
    bio = models.TextField(
        _("bio"),
        max_length=256,
        blank=True,
    )
    is_complete = models.BooleanField(
        _("is complete"),
        default=False,
    )

    class Meta(BaseModel.Meta):
        verbose_name = _("profile")
        verbose_name_plural = _("profiles")

    def __str__(self):
        return self.username

    def get_absolute_url(self):
        return reverse("profiles:profile_detail", kwargs={"username": self.username})

    def get_full_name_or_none(self) -> str | None:
        parts = [
            part for part in (self.first_name.strip(), self.last_name.strip()) if part
        ]
        return " ".join(parts) if parts else None

    def get_default_name(self) -> str:
        if display_name := self.display_name.strip():
            return display_name
        if full_name := self.get_full_name_or_none():
            return full_name
        return self.username
