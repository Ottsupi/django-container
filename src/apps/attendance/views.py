import logging

from django.http import HttpRequest
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView

from . import forms, models

logger = logging.getLogger(__name__)


def index(request: HttpRequest):
    org_units = models.OrgUnit.objects.all()
    members = models.Member.objects.all()
    context = {
        "org_units": org_units,
        "members": members,
    }

    return render(request, "apps/attendance/index.html", context)


class OrgUnitCreateView(CreateView):
    model = models.OrgUnit
    form_class = forms.OrgUnitForm
    template_name = "apps/attendance/org_unit/form.html"
    success_url = reverse_lazy("attendance:index")


class MemberCreateView(CreateView):
    model = models.Member
    form_class = forms.MemberForm
    template_name = "apps/attendance/member/form.html"
    success_url = reverse_lazy("attendance:index")
