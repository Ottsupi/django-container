import logging

from django.http import HttpRequest
from django.shortcuts import render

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
