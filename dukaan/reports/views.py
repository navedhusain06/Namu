from django.shortcuts import render
from django.views.generic import TemplateView

class ReportsDashboardView(TemplateView):
    template_name = 'reports/dashboard.html'

class SalesReportView(TemplateView):
    template_name = 'reports/sales.html'

class StockReportView(TemplateView):
    template_name = 'reports/stock.html'

class ProfitLossReportView(TemplateView):
    template_name = 'reports/profit_loss.html'