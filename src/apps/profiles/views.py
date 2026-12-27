from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.urls.base import reverse_lazy
from django.views.generic import CreateView, DetailView, RedirectView

from .forms import ProfileSetupForm
from .models import Profile


class ProfileSetupView(CreateView):
    model = Profile
    form_class = ProfileSetupForm
    template_name = "apps/profiles/setup_form.html"
    success_url = reverse_lazy("main:index")

    def form_valid(self, form):
        form.instance.user = self.request.user
        form.instance.is_complete = True
        return super().form_valid(form)


class MyProfileRedirectView(LoginRequiredMixin, RedirectView):
    def get_redirect_url(self, *args, **kwargs):
        try:
            profile = Profile.objects.get(user=self.request.user)
            return profile.get_absolute_url()
        except Profile.DoesNotExist:
            return reverse("profiles:setup_form")


class ProfileDetailView(DetailView):
    model = Profile
    template_name = "apps/profiles/detail.html"
    context_object_name = "profile"
    slug_field = "username"
    slug_url_kwarg = "username"


def detail(request: HttpRequest, username: str) -> HttpResponse:
    profile: Profile = get_object_or_404(Profile, username=username)
    is_owner = request.user.is_authenticated and profile.user == request.user
    context = {
        "profile": profile,
        "is_owner": is_owner,
    }
    return render(request, "apps/profiles/detail.html", context)
