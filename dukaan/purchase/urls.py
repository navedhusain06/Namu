from django.urls import path
from . import views

app_name = 'purchase'

urlpatterns = [
    path('', views.PurchaseListView.as_view(), name='list'),
    path('create/', views.PurchaseCreateView.as_view(), name='create'),
    path('<int:pk>/', views.PurchaseDetailView.as_view(), name='detail'),
    path('<int:pk>/edit/', views.PurchaseUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', views.PurchaseDeleteView.as_view(), name='delete'),
    path('bulk-delete/', views.PurchaseBulkDeleteView.as_view(), name='bulk_delete'),
]