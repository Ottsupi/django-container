import logging

from django.http import HttpRequest
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView

from . import forms, models

logger = logging.getLogger(__name__)


def index(request: HttpRequest):
    logger.debug("Accessed Hello world! view")

    message = "Attendance index"
    if request.user.is_authenticated:
        message = f"Hello {request.user.get_username()}!"

    context = {
        "message": message,
    }

    return render(request, "apps/attendance/dashboard.html", context)


class OrgUnitCreateView(CreateView):
    model = models.OrgUnit
    form_class = forms.OrgUnitForm
    template_name = "apps/attendance/forms/org_unit.html"
    success_url = reverse_lazy("attendance:index")
