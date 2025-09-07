from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.views import View
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Customer

class CustomerListView(ListView):
    model = Customer
    template_name = 'customer/customer_list.html'
    context_object_name = 'customers'
    paginate_by = 20

class CustomerDetailView(DetailView):
    model = Customer
    template_name = 'customer/customer_detail.html'
    context_object_name = 'customer'

class CustomerCreateView(CreateView):
    model = Customer
    fields = '__all__'
    template_name = 'customer/customer_form.html'
    success_url = reverse_lazy('customer:list')

class CustomerUpdateView(UpdateView):
    model = Customer
    fields = '__all__'
    template_name = 'customer/customer_form.html'
    success_url = reverse_lazy('customer:list')

class CustomerDeleteView(DeleteView):
    model = Customer
    template_name = 'customer/customer_confirm_delete.html'
    success_url = reverse_lazy('customer:list')
    
    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Customer deleted successfully!')
        return super().delete(request, *args, **kwargs)

class CustomerBulkDeleteView(View):
    def post(self, request):
        customer_ids = request.POST.getlist('customer_ids')
        if not customer_ids:
            messages.error(request, 'No customers selected for deletion.')
            return redirect('customer:list')
        
        try:
            customers = Customer.objects.filter(id__in=customer_ids)
            count = customers.count()
            customers.delete()
            messages.success(request, f'{count} customer(s) deleted successfully!')
        except Exception as e:
            messages.error(request, f'Error deleting customers: {str(e)}')
        
        return redirect('customer:list')
