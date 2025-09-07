from django import forms
from .models import Sale

class SaleForm(forms.ModelForm):
    class Meta:
        model = Sale
        fields = [
            'customer_name',
            'customer_phone',
            'total_amount',
            'discount_amount',
            'paid_amount',
            'payment_method',
            'status',
            'sale_date',
        ]
        widgets = {
            'sale_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }