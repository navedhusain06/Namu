from django import forms
from .models import Product, Sale, SaleItem, Purchase, PurchaseItem
from django.forms import inlineformset_factory


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'category', 'sku', 'barcode', 'image', 'purchase_price', 'selling_price', 'on_hand', 'low_stock_threshold']


SaleItemFormSet = inlineformset_factory(
    Sale, SaleItem,
    fields=['product', 'quantity', 'price'],
    extra=1, can_delete=False
)


PurchaseItemFormSet = inlineformset_factory(
    Purchase, PurchaseItem,
    fields=['product', 'quantity', 'price'],
    extra=1, can_delete=False
)