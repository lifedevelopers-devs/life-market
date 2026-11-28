from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.staticfiles import finders
from django.db.models import Q
from django.http import FileResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.template.response import TemplateResponse

from .forms import CatalogForm
from .models import Catalog, Category, Order


def manifest(request):
    return TemplateResponse(
        request,
        "LIFE_MARKET/manifest.webmanifest",
        content_type="application/manifest+json",
    )


def service_worker(request):
    path = finders.find("sw.js")
    return FileResponse(open(path, "rb"), content_type="application/javascript")


def catalog_list(request):
    products = Catalog.objects.filter(in_stock=True).select_related("category", "seller")
    categories = Category.objects.all()

    selected_category = request.GET.get("category")
    if selected_category:
        products = products.filter(category__id=selected_category)

    query = request.GET.get("q", "").strip()
    if query:
        products = products.filter(
            Q(products_name__icontains=query)
            | Q(description__icontains=query)
        )

    context = {
        "products": products,
        "categories": categories,
        "selected_category": selected_category,
        "query": query,
    }
    return render(request, "LIFE_MARKET/catalog_list.html", context)


def product_detail(request, pk):
    product = get_object_or_404(Catalog.objects.select_related("category", "seller"), pk=pk)

    if request.method == "POST":
        if not request.user.is_authenticated:
            messages.warning(request, "Buyurtma berish uchun avval tizimga kiring.")
            return redirect("accounts:login")

        if not product.in_stock:
            messages.error(request, "Bu mahsulot hozir omborda mavjud emas.")
            return redirect("life_market:product_detail", pk=product.pk)

        raw_quantity = request.POST.get("quantity", "1")
        try:
            quantity = int(raw_quantity)
        except (TypeError, ValueError):
            quantity = 0

        if quantity < 1:
            messages.error(request, "Mahsulot soni kamida 1 ta bo‘lishi kerak.")
            return redirect("life_market:product_detail", pk=product.pk)

        order = Order.objects.create(
            buyer=request.user,
            product=product,
            quantity=quantity,
        )
        messages.success(
            request,
            f"Buyurtma #{order.pk} qabul qilindi. Jami: {order.total_price}",
        )
        return redirect("life_market:product_detail", pk=product.pk)

    return render(request, "LIFE_MARKET/product_detail.html", {"product": product})


@login_required
def product_create(request):
    if request.user.role != request.user.Role.SELLER:
        messages.error(request, "Faqat sotuvchilar yangi mahsulot qo‘sha oladi.")
        return redirect("life_market:catalog_list")

    if request.method == "POST":
        form = CatalogForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.seller = request.user
            product.save()
            messages.success(request, f"“{product.products_name}” muvaffaqiyatli qo‘shildi.")
            return redirect("life_market:product_detail", pk=product.pk)
    else:
        form = CatalogForm()

    return render(request, "LIFE_MARKET/product_form.html", {"form": form})
