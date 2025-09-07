from django.urls import path
from . import views

app_name = 'reports'

urlpatterns = [
    path('', views.ReportsDashboardView.as_view(), name='dashboard'),
    path('sales/', views.SalesReportView.as_view(), name='sales'),
    path('stock/', views.StockReportView.as_view(), name='stock'),
    path('profit-loss/', views.ProfitLossReportView.as_view(), name='profit_loss'),
]