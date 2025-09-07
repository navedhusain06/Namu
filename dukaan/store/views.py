from django.shortcuts import render
from django.db.models import Sum, Count, Q, F
from django.utils import timezone
from datetime import datetime, timedelta
from products.models import Product
from sales.models import Sale, SaleItem
from purchase.models import Purchase, PurchaseItem
from customer.models import Customer

def dashboard(request):
    # Get current date and calculate date ranges
    today = timezone.now().date()
    week_ago = today - timedelta(days=7)
    month_ago = today - timedelta(days=30)
    
    # Sales Statistics
    today_sales = Sale.objects.filter(sale_date__date=today, status='completed')
    week_sales = Sale.objects.filter(sale_date__date__gte=week_ago, status='completed')
    month_sales = Sale.objects.filter(sale_date__date__gte=month_ago, status='completed')
    
    today_revenue = today_sales.aggregate(total=Sum('final_amount'))['total'] or 0
    week_revenue = week_sales.aggregate(total=Sum('final_amount'))['total'] or 0
    month_revenue = month_sales.aggregate(total=Sum('final_amount'))['total'] or 0
    
    # Product Statistics
    total_products = Product.objects.count()
    low_stock_products = Product.objects.filter(current_stock__lte=F('minimum_stock')).count()
    out_of_stock_products = Product.objects.filter(current_stock=0).count()
    
    # Customer Statistics
    total_customers = Customer.objects.count()
    new_customers_this_month = Customer.objects.filter(created_at__date__gte=month_ago).count()
    
    # Recent Sales
    recent_sales = Sale.objects.filter(status='completed').order_by('-sale_date')[:10]
    
    # Low Stock Products
    low_stock_items = Product.objects.filter(current_stock__lte=F('minimum_stock')).order_by('current_stock')[:5]
    
    # Top Selling Products (last 30 days)
    top_products = SaleItem.objects.filter(
        sale__sale_date__date__gte=month_ago,
        sale__status='completed'
    ).values('product__name').annotate(
        total_sold=Sum('quantity')
    ).order_by('-total_sold')[:5]
    
    # Sales Chart Data (last 7 days)
    sales_chart_data = []
    for i in range(7):
        date = today - timedelta(days=i)
        daily_sales = Sale.objects.filter(
            sale_date__date=date, 
            status='completed'
        ).aggregate(total=Sum('final_amount'))['total'] or 0
        sales_chart_data.append({
            'date': date.strftime('%Y-%m-%d'),
            'amount': float(daily_sales)
        })
    sales_chart_data.reverse()
    
    context = {
        'today_revenue': today_revenue,
        'week_revenue': week_revenue,
        'month_revenue': month_revenue,
        'total_products': total_products,
        'low_stock_products': low_stock_products,
        'out_of_stock_products': out_of_stock_products,
        'total_customers': total_customers,
        'new_customers_this_month': new_customers_this_month,
        'recent_sales': recent_sales,
        'low_stock_items': low_stock_items,
        'top_products': top_products,
        'sales_chart_data': sales_chart_data,
    }
    
    return render(request, 'store/dashboard.html', context)
