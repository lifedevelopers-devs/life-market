from django.urls import path
from . import views

app_name = "life_market"

urlpatterns = [
    path("", views.catalog_list, name="catalog_list"),
    path("product/<int:pk>/", views.product_detail, name="product_detail"),
    path("product/new/", views.product_create, name="product_create"),
    path("manifest.webmanifest", views.manifest, name="manifest"),
    path("sw.js", views.service_worker, name="service_worker"),
]
