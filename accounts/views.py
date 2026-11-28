from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import redirect, render
from django.views.generic import CreateView

from LIFE_MARKET.forms import CatalogForm
from LIFE_MARKET.models import Catalog, Order

from .forms import CustomUserCreationForm
from .models import CustomUser


class RegisterView(CreateView):
    form_class = CustomUserCreationForm
    template_name = "accounts/register.html"
    success_url = "/accounts/dashboard/"

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response


class CustomLoginView(LoginView):
    template_name = "accounts/login.html"


class CustomLogoutView(LogoutView):
    pass


@login_required
def dashboard(request):
    user = request.user
    context = {"user": user}

    if user.role == CustomUser.Role.SELLER:
        context["products"] = Catalog.objects.filter(seller=user).select_related("category")
        context["product_form"] = CatalogForm()
    else:
        context["orders"] = (
            Order.objects.filter(buyer=user)
            .select_related("product", "product__category")
            .order_by("-created_at")
        )

    return render(request, "accounts/dashboard.html", context)
