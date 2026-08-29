from django.urls import path
from . import views

urlpatterns = [
    path('', views.BillingCreateView.as_view(), name='billing_form'),    
    path('invoice/<int:pk>/', views.InvoiceSummaryDetailView.as_view(), name='invoice_summary'),
    path('history/', views.PurchaseHistoryListView.as_view(), name='purchase_history'),
]