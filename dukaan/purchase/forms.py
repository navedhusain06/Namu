from django import forms
from .models import Purchase

class PurchaseForm(forms.ModelForm):
    class Meta:
        model = Purchase
        fields = [
            'supplier_name',
            'supplier_phone',
            'total_amount',
            'paid_amount',
            'status',
            'purchase_date',
            # Yahan sirf model ki actual fields likhein
        ]
        widgets = {
            'purchase_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }