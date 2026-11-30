from django.urls import path

from . import views

app_name = "attendance"

urlpatterns = [
    path("", views.index, name="index"),
    path("org_units/create", views.OrgUnitCreateView.as_view(), name="org_unit_create"),
    path("members/create", views.MemberCreateView.as_view(), name="member_create"),
]
