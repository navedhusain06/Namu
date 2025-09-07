from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.views import View
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Sale
from .forms import SaleForm  # Add this import

class SaleListView(ListView):
    model = Sale
    template_name = 'sales/sale_list.html'
    context_object_name = 'sales'
    paginate_by = 20

class SaleDetailView(DetailView):
    model = Sale
    template_name = 'sales/sale_detail.html'
    context_object_name = 'sale'

class SaleCreateView(CreateView):
    model = Sale
    fields = '__all__'
    template_name = 'sales/sale_form.html'
    success_url = reverse_lazy('sales:list')

class SaleUpdateView(UpdateView):
    model = Sale
    fields = '__all__'
    template_name = 'sales/sale_form.html'
    success_url = reverse_lazy('sales:list')

class SaleDeleteView(DeleteView):
    model = Sale
    template_name = 'sales/sale_confirm_delete.html'
    success_url = reverse_lazy('sales:list')
    
    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Sale deleted successfully!')
        return super().delete(request, *args, **kwargs)

class SaleBulkDeleteView(View):
    def post(self, request):
        sale_ids = request.POST.getlist('sale_ids')
        if not sale_ids:
            messages.error(request, 'No sales selected for deletion.')
            return redirect('sales:list')
        
        try:
            sales = Sale.objects.filter(id__in=sale_ids)
            count = sales.count()
            sales.delete()
            messages.success(request, f'{count} sale(s) deleted successfully!')
        except Exception as e:
            messages.error(request, f'Error deleting sales: {str(e)}')
        
        return redirect('sales:list')



class SaleCreateView(CreateView):
    model = Sale
    form_class = SaleForm  # Change this line
    template_name = 'sales/sale_form.html'
    success_url = reverse_lazy('sales:list')

class SaleUpdateView(UpdateView):
    model = Sale
    form_class = SaleForm  # Change this line
    template_name = 'sales/sale_form.html'
    success_url = reverse_lazy('sales:list')
