from django.contrib import admin
from .models import Product, Invoice, InvoiceItem, Denomination

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('product_id', 'name', 'available_stocks', 'price_of_one_unit')
    search_fields = ('product_id', 'name')
    list_editable = ('available_stocks', 'price_of_one_unit') 

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer_email', 'net_price', 'status', 'created_at')
    search_fields = ('customer_email', 'id')
    list_filter = ('status', 'created_at')
    readonly_fields = ('total_price_without_tax', 'total_tax_payable', 'net_price', 'cash_paid', 'balance_payable')

# Registered independently since the inline was removed
@admin.register(InvoiceItem)
class InvoiceItemAdmin(admin.ModelAdmin):
    list_display = ('invoice', 'product', 'quantity', 'total_price')
    search_fields = ('invoice__id', 'product__name')
    readonly_fields = ('unit_price', 'purchase_price', 'tax_payable', 'total_price')

@admin.register(Denomination)
class DenominationAdmin(admin.ModelAdmin):
    list_display = ('value', 'count')
    list_editable = ('count',)