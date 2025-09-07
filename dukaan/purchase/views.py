from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.views import View
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Purchase
from .forms import PurchaseForm

class PurchaseListView(ListView):
    model = Purchase
    template_name = 'purchase/purchase_list.html'
    context_object_name = 'purchases'
    paginate_by = 20

class PurchaseDetailView(DetailView):
    model = Purchase
    template_name = 'purchase/purchase_detail.html'
    context_object_name = 'purchase'

class PurchaseCreateView(CreateView):
    model = Purchase
    fields = '__all__'
    template_name = 'purchase/purchase_form.html'
    success_url = reverse_lazy('purchase:list')

class PurchaseUpdateView(UpdateView):
    model = Purchase
    fields = '__all__'
    template_name = 'purchase/purchase_form.html'
    success_url = reverse_lazy('purchase:list')

class PurchaseDeleteView(DeleteView):
    model = Purchase
    template_name = 'purchase/purchase_confirm_delete.html'
    success_url = reverse_lazy('purchase:list')
    
    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Purchase deleted successfully!')
        return super().delete(request, *args, **kwargs)

class PurchaseBulkDeleteView(View):
    def post(self, request):
        purchase_ids = request.POST.getlist('purchase_ids')
        if not purchase_ids:
            messages.error(request, 'No purchases selected for deletion.')
            return redirect('purchase:list')
        
        try:
            purchases = Purchase.objects.filter(id__in=purchase_ids)
            count = purchases.count()
            purchases.delete()
            messages.success(request, f'{count} purchase(s) deleted successfully!')
        except Exception as e:
            messages.error(request, f'Error deleting purchases: {str(e)}')
        
        return redirect('purchase:list')




class PurchaseCreateView(CreateView):
    model = Purchase
    form_class = PurchaseForm
    template_name = 'purchase/purchase_form.html'
    success_url = reverse_lazy('purchase:list')

class PurchaseUpdateView(UpdateView):
    model = Purchase
    form_class = PurchaseForm
    template_name = 'purchase/purchase_form.html'
    success_url = reverse_lazy('purchase:list')
