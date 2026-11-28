from django.conf import settings
from django.db import models
from decimal import Decimal
from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Kategoriya nomi")

    def __str__(self):
        return self.name


class Catalog(models.Model):
    seller = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="products",
        verbose_name="Sotuvchi",
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="products",
        verbose_name="Kategoriya",
    )
    image = models.ImageField(upload_to="katalog/", null=True, blank=True, verbose_name="Rasm")
    products_name = models.CharField(max_length=120, verbose_name="Mahsulot nomi")
    description = models.TextField(max_length=500, blank=True, verbose_name="Tavsif")
    price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Narxi")
    in_stock = models.BooleanField(default=True, verbose_name="Omborda bormi?")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.products_name




class Order(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Kutilmoqda"
        PAID = "paid", "To'langan"
        SHIPPED = "shipped", "Yuborilgan"
        DELIVERED = "delivered", "Yetkazilgan"
        CANCELLED = "cancelled", "Bekor qilingan"

    buyer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="orders",
        verbose_name="Xaridor",
    )
    product = models.ForeignKey(
        Catalog,
        on_delete=models.PROTECT,
        related_name="orders",
        verbose_name="Mahsulot",
    )
    quantity = models.PositiveIntegerField(
        default=1,
        validators=[MinValueValidator(1)],
        verbose_name="Soni",
    )
    total_price = models.DecimalField(
        max_digits=14,
        decimal_places=2,
        editable=False,
        verbose_name="Jami summa",
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        verbose_name="Holati",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Yaratilgan vaqt",
    )

    def save(self, *args, **kwargs):
        self.total_price = self.product.price * Decimal(self.quantity)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Buyurtma #{self.pk} — {self.product.products_name} ({self.quantity} dona)"