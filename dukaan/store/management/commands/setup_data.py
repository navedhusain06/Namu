from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from category.models import Category
from products.models import Product
from customer.models import Customer
from sales.models import Sale, SaleItem
from purchase.models import Purchase, PurchaseItem
from django.utils import timezone
from decimal import Decimal

class Command(BaseCommand):
    help = 'Setup initial data for the shop management system'

    def handle(self, *args, **options):
        self.stdout.write('Setting up initial data...')
        
        # Create superuser
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@dukaan.com', 'admin123')
            self.stdout.write(self.style.SUCCESS('Superuser created: admin/admin123'))
        
        # Create categories
        categories_data = [
            {'name': 'Kirana', 'description': 'Daily essentials and groceries'},
            {'name': 'Dairy', 'description': 'Milk, cheese, yogurt and dairy products'},
            {'name': 'Snacks', 'description': 'Chips, biscuits, and ready-to-eat snacks'},
            {'name': 'Beverages', 'description': 'Soft drinks, juices, and energy drinks'},
            {'name': 'Personal Care', 'description': 'Soap, shampoo, toothpaste and hygiene products'},
            {'name': 'Household', 'description': 'Cleaning supplies and household items'},
        ]
        
        categories = {}
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={'description': cat_data['description']}
            )
            categories[cat_data['name']] = category
            if created:
                self.stdout.write(f'Created category: {category.name}')
        
        # Create products
        products_data = [
            # Kirana
            {'name': 'Basmati Rice 1kg', 'category': 'Kirana', 'purchase_price': 80, 'selling_price': 100, 'stock': 50, 'min_stock': 10},
            {'name': 'Wheat Flour 1kg', 'category': 'Kirana', 'purchase_price': 35, 'selling_price': 45, 'stock': 30, 'min_stock': 5},
            {'name': 'Red Lentils 500g', 'category': 'Kirana', 'purchase_price': 60, 'selling_price': 75, 'stock': 25, 'min_stock': 5},
            {'name': 'Cooking Oil 1L', 'category': 'Kirana', 'purchase_price': 120, 'selling_price': 150, 'stock': 20, 'min_stock': 5},
            {'name': 'Salt 1kg', 'category': 'Kirana', 'purchase_price': 15, 'selling_price': 20, 'stock': 40, 'min_stock': 10},
            
            # Dairy
            {'name': 'Fresh Milk 1L', 'category': 'Dairy', 'purchase_price': 50, 'selling_price': 60, 'stock': 15, 'min_stock': 5},
            {'name': 'Paneer 200g', 'category': 'Dairy', 'purchase_price': 80, 'selling_price': 100, 'stock': 10, 'min_stock': 3},
            {'name': 'Butter 100g', 'category': 'Dairy', 'purchase_price': 45, 'selling_price': 55, 'stock': 12, 'min_stock': 3},
            {'name': 'Yogurt 500g', 'category': 'Dairy', 'purchase_price': 30, 'selling_price': 40, 'stock': 8, 'min_stock': 2},
            
            # Snacks
            {'name': 'Potato Chips', 'category': 'Snacks', 'purchase_price': 20, 'selling_price': 30, 'stock': 25, 'min_stock': 5},
            {'name': 'Biscuits Pack', 'category': 'Snacks', 'purchase_price': 25, 'selling_price': 35, 'stock': 20, 'min_stock': 5},
            {'name': 'Namkeen Mix', 'category': 'Snacks', 'purchase_price': 40, 'selling_price': 55, 'stock': 15, 'min_stock': 3},
            
            # Beverages
            {'name': 'Coca Cola 500ml', 'category': 'Beverages', 'purchase_price': 25, 'selling_price': 35, 'stock': 30, 'min_stock': 10},
            {'name': 'Orange Juice 1L', 'category': 'Beverages', 'purchase_price': 60, 'selling_price': 80, 'stock': 12, 'min_stock': 3},
            {'name': 'Energy Drink', 'category': 'Beverages', 'purchase_price': 35, 'selling_price': 50, 'stock': 18, 'min_stock': 5},
            
            # Personal Care
            {'name': 'Shampoo 400ml', 'category': 'Personal Care', 'purchase_price': 120, 'selling_price': 150, 'stock': 8, 'min_stock': 2},
            {'name': 'Toothpaste 100g', 'category': 'Personal Care', 'purchase_price': 45, 'selling_price': 60, 'stock': 15, 'min_stock': 3},
            {'name': 'Soap Bar', 'category': 'Personal Care', 'purchase_price': 25, 'selling_price': 35, 'stock': 20, 'min_stock': 5},
            
            # Household
            {'name': 'Dish Soap 500ml', 'category': 'Household', 'purchase_price': 40, 'selling_price': 55, 'stock': 10, 'min_stock': 2},
            {'name': 'Floor Cleaner 1L', 'category': 'Household', 'purchase_price': 80, 'selling_price': 110, 'stock': 6, 'min_stock': 2},
        ]
        
        products = {}
        for prod_data in products_data:
            product, created = Product.objects.get_or_create(
                name=prod_data['name'],
                defaults={
                    'category': categories[prod_data['category']],
                    'purchase_price': Decimal(str(prod_data['purchase_price'])),
                    'selling_price': Decimal(str(prod_data['selling_price'])),
                    'current_stock': prod_data['stock'],
                    'minimum_stock': prod_data['min_stock'],
                    'description': f'High quality {prod_data["name"].lower()}'
                }
            )
            products[prod_data['name']] = product
            if created:
                self.stdout.write(f'Created product: {product.name}')
        
        # Create customers
        customers_data = [
            {'name': 'Rajesh Kumar', 'phone': '9876543210', 'email': 'rajesh@email.com', 'address': '123 Main Street, Delhi'},
            {'name': 'Priya Sharma', 'phone': '9876543211', 'email': 'priya@email.com', 'address': '456 Park Avenue, Mumbai'},
            {'name': 'Amit Singh', 'phone': '9876543212', 'email': 'amit@email.com', 'address': '789 Garden Road, Bangalore'},
            {'name': 'Sneha Patel', 'phone': '9876543213', 'email': 'sneha@email.com', 'address': '321 Lake View, Chennai'},
            {'name': 'Vikram Reddy', 'phone': '9876543214', 'email': 'vikram@email.com', 'address': '654 Hill Station, Hyderabad'},
        ]
        
        customers = {}
        for cust_data in customers_data:
            customer, created = Customer.objects.get_or_create(
                phone=cust_data['phone'],
                defaults={
                    'name': cust_data['name'],
                    'email': cust_data['email'],
                    'address': cust_data['address'],
                    'credit_limit': Decimal('5000.00')
                }
            )
            customers[cust_data['name']] = customer
            if created:
                self.stdout.write(f'Created customer: {customer.name}')
        
        # Create sample sales
        sales_data = [
            {
                'customer': 'Rajesh Kumar',
                'items': [
                    {'product': 'Basmati Rice 1kg', 'quantity': 2, 'unit_price': 100},
                    {'product': 'Cooking Oil 1L', 'quantity': 1, 'unit_price': 150},
                    {'product': 'Fresh Milk 1L', 'quantity': 3, 'unit_price': 60},
                ],
                'discount': 20,
                'payment_method': 'cash'
            },
            {
                'customer': 'Priya Sharma',
                'items': [
                    {'product': 'Wheat Flour 1kg', 'quantity': 3, 'unit_price': 45},
                    {'product': 'Paneer 200g', 'quantity': 2, 'unit_price': 100},
                    {'product': 'Biscuits Pack', 'quantity': 1, 'unit_price': 35},
                ],
                'discount': 0,
                'payment_method': 'upi'
            },
            {
                'customer': 'Amit Singh',
                'items': [
                    {'product': 'Coca Cola 500ml', 'quantity': 6, 'unit_price': 35},
                    {'product': 'Potato Chips', 'quantity': 2, 'unit_price': 30},
                    {'product': 'Energy Drink', 'quantity': 2, 'unit_price': 50},
                ],
                'discount': 15,
                'payment_method': 'card'
            }
        ]
        
        for sale_data in sales_data:
            customer = customers[sale_data['customer']]
            sale = Sale.objects.create(
                customer=customer,
                customer_name=customer.name,
                customer_phone=customer.phone,
                total_amount=sum(item['quantity'] * item['unit_price'] for item in sale_data['items']),
                discount_amount=sale_data['discount'],
                final_amount=sum(item['quantity'] * item['unit_price'] for item in sale_data['items']) - sale_data['discount'],
                paid_amount=sum(item['quantity'] * item['unit_price'] for item in sale_data['items']) - sale_data['discount'],
                payment_method=sale_data['payment_method'],
                sale_date=timezone.now()
            )
            
            for item_data in sale_data['items']:
                product = products[item_data['product']]
                SaleItem.objects.create(
                    sale=sale,
                    product=product,
                    quantity=item_data['quantity'],
                    unit_price=Decimal(str(item_data['unit_price']))
                )
                
                # Update stock
                product.current_stock -= item_data['quantity']
                product.save()
            
            self.stdout.write(f'Created sale: #{sale.id} for {customer.name}')
        
        # Create sample purchases
        purchases_data = [
            {
                'supplier': 'ABC Wholesale',
                'items': [
                    {'product': 'Basmati Rice 1kg', 'quantity': 100, 'unit_price': 80},
                    {'product': 'Wheat Flour 1kg', 'quantity': 50, 'unit_price': 35},
                ],
                'payment_method': 'credit'
            },
            {
                'supplier': 'XYZ Dairy',
                'items': [
                    {'product': 'Fresh Milk 1L', 'quantity': 50, 'unit_price': 50},
                    {'product': 'Paneer 200g', 'quantity': 20, 'unit_price': 80},
                ],
                'payment_method': 'cash'
            }
        ]
        
        for purchase_data in purchases_data:
            purchase = Purchase.objects.create(
                supplier_name=purchase_data['supplier'],
                total_amount=sum(item['quantity'] * item['unit_price'] for item in purchase_data['items']),
                paid_amount=0 if purchase_data['payment_method'] == 'credit' else sum(item['quantity'] * item['unit_price'] for item in purchase_data['items']),
                purchase_date=timezone.now()
            )
            
            for item_data in purchase_data['items']:
                product = products[item_data['product']]
                PurchaseItem.objects.create(
                    purchase=purchase,
                    product=product,
                    quantity=item_data['quantity'],
                    unit_price=Decimal(str(item_data['unit_price']))
                )
                
                # Update stock
                product.current_stock += item_data['quantity']
                product.save()
            
            self.stdout.write(f'Created purchase: #{purchase.id} from {purchase_data["supplier"]}')
        
        self.stdout.write(self.style.SUCCESS('Initial data setup completed successfully!'))
        self.stdout.write('You can now login with: admin/admin123')