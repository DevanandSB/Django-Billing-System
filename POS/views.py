import threading, math
from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.views.generic import DetailView, ListView, TemplateView
from django.core.mail import send_mail
from .models import Product, Invoice, InvoiceItem, Denomination

class PurchaseHistoryListView(ListView):
    model = Invoice
    template_name = 'POS/purchase_history.html'
    context_object_name = 'invoices'
    
    def get_queryset(self):
        email = self.request.GET.get('email')
        if email:
            return Invoice.objects.filter(customer_email__icontains=email)
        return Invoice.objects.none()

class BillingCreateView(TemplateView):
    template_name = 'POS/billing_form.html'

    def get_context_data(self, **kwargs):
        return super().get_context_data(products=Product.objects.filter(available_stocks__gt=0), denominations=Denomination.objects.order_by('-value'), **kwargs)

    def post(self, request, *args, **kwargs):
        inv = Invoice.objects.create(customer_email=request.POST.get('customer_email'), cash_paid=float(request.POST.get('cash_paid', 0.0)))
        
        items = []
        total_base = 0.0
        total_tax = 0.0

        #total
        for p_id, qty in zip(request.POST.getlist('product_id[]'), request.POST.getlist('quantity[]')):
            if p_id and qty: 
                p = get_object_or_404(Product, pk=p_id)
                q = int(qty)
                
                # for one item
                item_base_price = p.price_of_one_unit * q
                item_tax = item_base_price * (p.tax_percentage / 100)
                
                # total
                total_base += item_base_price
                total_tax += item_tax
                
                items.append(InvoiceItem(invoice=inv, product=p, quantity=q, unit_price=p.price_of_one_unit, purchase_price=item_base_price, tax_payable=item_tax, total_price=item_base_price + item_tax))
                
                p.available_stocks -= q
                p.save()

        InvoiceItem.objects.bulk_create(items)

        inv.total_price_without_tax = total_base
        inv.total_tax_payable = total_tax
        inv.net_price = math.floor(total_base + total_tax)
        inv.balance_payable = inv.cash_paid - inv.net_price
        inv.save()

        # sending mail using thread concept.
        email_subject = f"Invoice #{inv.id}"
        email_message = f"Your total is {inv.net_price}. Thank you for shopping with us!"
        sender_email = "devanandsbofficial@gmail.com" 
        recipient_list = [inv.customer_email]

        def send_background_email():
            send_mail(subject=email_subject, message=email_message, from_email=sender_email, recipient_list=recipient_list, fail_silently=True)

        email_worker = threading.Thread(target=send_background_email)
        email_worker.start()
        return redirect('invoice_summary', pk=inv.id)
    
class InvoiceSummaryDetailView(DetailView):
    model = Invoice
    template_name = 'POS/invoice_summary.html'


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        balance = self.object.balance_payable
        
        breakdown = {}
        for denom in Denomination.objects.order_by('-value'):
            if balance <= 0: 
                break
                
            # notes what we have in our cash counter
            count = min(int(balance // denom.value), denom.count)
            if count > 0:
                breakdown[denom.value] = count
                balance -= count * denom.value
                
                # deduct the notes from cash counter
                denom.count -= count
                denom.save()
                
        context['balance_breakdown'] = breakdown
        return context


