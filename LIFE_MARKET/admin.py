from django.contrib import admin
from LIFE_MARKET.models import Catalog , Category , Order


@admin.register(Catalog)
class CatalogAdmin(admin.ModelAdmin):
    list_display = ("id", "products_name", "in_stock")
    list_filter = ("in_stock",)
    search_fields = ("products_name",)



@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "buyer", "product", "quantity", "total_price", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("buyer__username", "product__products_name")