from django import forms
from .models import Catalog


class CatalogForm(forms.ModelForm):
    class Meta:
        model = Catalog
        fields = ("category", "products_name", "description", "price", "in_stock", "image")
        widgets = {
            "products_name": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "price": forms.NumberInput(attrs={"class": "form-control", "step": "0.01", "min": "0"}),
            "category": forms.Select(attrs={"class": "form-control"}),
            "in_stock": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "image": forms.ClearableFileInput(attrs={"class": "form-control"}),
        }
