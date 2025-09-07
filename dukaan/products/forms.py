from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            'name', 'description', 'category', 'sku', 'barcode',
            'purchase_price', 'selling_price', 'current_stock', 
            'minimum_stock', 'image', 'is_active'
        ]
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter product name'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-input',
                'rows': 3,
                'placeholder': 'Enter product description'
            }),
            'category': forms.Select(attrs={
                'class': 'form-select'
            }),
            'sku': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Auto-generated if left empty'
            }),
            'barcode': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter barcode'
            }),
            'purchase_price': forms.NumberInput(attrs={
                'class': 'form-input',
                'step': '0.01',
                'min': '0.01'
            }),
            'selling_price': forms.NumberInput(attrs={
                'class': 'form-input',
                'step': '0.01',
                'min': '0.01'
            }),
            'current_stock': forms.NumberInput(attrs={
                'class': 'form-input',
                'min': '0'
            }),
            'minimum_stock': forms.NumberInput(attrs={
                'class': 'form-input',
                'min': '0'
            }),
            'image': forms.FileInput(attrs={
                'class': 'form-input',
                'accept': 'image/*'
            }),
            'is_active': forms.CheckboxInput(attrs={
                'class': 'w-4 h-4 text-primary-600 bg-gray-100 border-gray-300 rounded focus:ring-primary-500 dark:focus:ring-primary-600 dark:ring-offset-gray-800 focus:ring-2 dark:bg-gray-700 dark:border-gray-600'
            })
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].empty_label = "Select a category"
        
        # Add labels
        self.fields['name'].label = 'Product Name'
        self.fields['description'].label = 'Description'
        self.fields['category'].label = 'Category'
        self.fields['sku'].label = 'SKU'
        self.fields['barcode'].label = 'Barcode'
        self.fields['purchase_price'].label = 'Purchase Price (₹)'
        self.fields['selling_price'].label = 'Selling Price (₹)'
        self.fields['current_stock'].label = 'Current Stock'
        self.fields['minimum_stock'].label = 'Minimum Stock'
        self.fields['image'].label = 'Product Image'
        self.fields['is_active'].label = 'Active'