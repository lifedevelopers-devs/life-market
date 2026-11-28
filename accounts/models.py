from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    class Role(models.TextChoices):
        BUYER = "buyer" , "Xaridor"
        SELLER = "seller" ,  "Sotuvchi"
        ADMIN = "admin" , "Admin"

    role = models.CharField(
    max_length=20,
    choices=Role.choices,
    default=Role.BUYER , 
    verbose_name="Rol"
    
)
    phone = models.CharField(
        max_length=20,
        blank=True,
        verbose_name="Telefon raqam" ,
    )
    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"

    

    
