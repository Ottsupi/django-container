from django.contrib import admin

from . import models

admin.site.register(models.Organization)
admin.site.register(models.OrgUnit)
admin.site.register(models.OrgUnitOfficer)
admin.site.register(models.Session)
admin.site.register(models.Member)
admin.site.register(models.Attendance)
