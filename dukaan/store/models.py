from django.db import models
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.utils import timezone


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        abstract = True


class Category(TimeStampedModel):
    name = models.CharField(max_length=100, unique=True)
    def __str__(self):
        return self.name


class Product(TimeStampedModel):
    name = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    sku = models.CharField(max_length=50, blank=True)
    barcode = models.CharField(max_length=50, blank=True)
    image = models.ImageField(upload_to='products/', blank=True, null=True)


    purchase_price = models.DecimalField(max_digits=10, decimal_places=2, default=0) # latest cost
    selling_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)


    on_hand = models.DecimalField(max_digits=10, decimal_places=2, default=0) # current stock qty
    low_stock_threshold = models.DecimalField(max_digits=10, decimal_places=2, default=0)


    def __str__(self):
        return self.name


class Customer(TimeStampedModel):
    name = models.CharField(max_length=200)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    def __str__(self):
        return self.name


class Supplier(TimeStampedModel):
    name = models.CharField(max_length=200)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    def __str__(self):
        return self.name


# Purchases (stock IN)
class Purchase(TimeStampedModel):
    supplier = models.ForeignKey(Supplier, on_delete=models.PROTECT)
    bill_no = models.CharField(max_length=50, blank=True)
    date = models.DateField(default=timezone.now)
    notes = models.TextField(blank=True)


    @property
    def total_amount(self):
        return sum(item.subtotal for item in self.items.all())


    def __str__(self):
        return f"Purchase #{self.id} - {self.supplier.name}"


class PurchaseItem(models.Model):
    purchase = models.ForeignKey(Purchase, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    price = models.DecimalField(max_digits=10, decimal_places=2) # per unit cost


    @property
    def subtotal(self):
        return self.quantity * self.price


# Sales (stock OUT)
class Sale(TimeStampedModel):
    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True, blank=True)
    invoice_no = models.CharField(max_length=50, blank=True)
    date = models.DateField(default=timezone.now)
    notes = models.TextField(blank=True)


    @property
    def total_amount(self):
        return sum(item.subtotal for item in self.items.all())


    def __str__(self):
        return f"Sale #{self.id}"


class SaleItem(models.Model):
    sale = models.ForeignKey(Sale, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    price = models.DecimalField(max_digits=10, decimal_places=2) # per unit selling price


    @property
    def subtotal(self):
        return self.quantity * self.price


# --- Stock update signals (simple & reliable for MVP) ---
@receiver(post_save, sender=PurchaseItem)
def increase_stock_on_purchase(sender, instance, created, **kwargs):
    if created:
        p = instance.product
        p.on_hand = (p.on_hand or 0) + instance.quantity
        p.purchase_price = instance.price # track latest cost
        p.save(update_fields=['on_hand', 'purchase_price', 'updated_at'])


@receiver(post_delete, sender=PurchaseItem)
def decrease_stock_on_purchase_delete(sender, instance, **kwargs):
    p = instance.product
    p.on_hand = (p.on_hand or 0) - instance.quantity
    p.save(update_fields=['on_hand', 'updated_at'])


@receiver(post_save, sender=SaleItem)
def decrease_stock_on_sale(sender, instance, created, **kwargs):
    if created:
        p = instance.product
        p.on_hand = (p.on_hand or 0) - instance.quantity
        p.selling_price = instance.price # track last sale price
        p.save(update_fields=['on_hand', 'selling_price', 'updated_at'])


@receiver(post_delete, sender=SaleItem)
def increase_stock_on_sale_delete(sender, instance, **kwargs):
    p = instance.product
    p.on_hand = (p.on_hand or 0) + instance.quantity
    p.save(update_fields=['on_hand', 'updated_at'])