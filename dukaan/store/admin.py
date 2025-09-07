from django.contrib import admin
from .models import Category, Product, Customer, Supplier, Purchase, PurchaseItem, Sale, SaleItem


class PurchaseItemInline(admin.TabularInline):
    model = PurchaseItem
    extra = 1


@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    date_hierarchy = 'date'
    list_display = ('id', 'supplier', 'date', 'total_amount')
    inlines = [PurchaseItemInline]


class SaleItemInline(admin.TabularInline):
    model = SaleItem
    extra = 1


@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    date_hierarchy = 'date'
    list_display = ('id', 'customer', 'date', 'total_amount')
    inlines = [SaleItemInline]


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'on_hand', 'purchase_price', 'selling_price')
    list_filter = ('category',)
    search_fields = ('name', 'sku', 'barcode')


admin.site.register(Category)
admin.site.register(Customer)
admin.site.register(Supplier)