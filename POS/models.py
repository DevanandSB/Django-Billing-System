from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Product(models.Model):
    product_id = models.CharField(max_length=50, unique=True, primary_key=True)
    name = models.CharField(max_length=255, db_index=True)
    available_stocks = models.PositiveIntegerField(default=0)
    price_of_one_unit = models.FloatField(validators=[MinValueValidator(0.0)])
    tax_percentage = models.FloatField( validators=[MinValueValidator(0.0), MaxValueValidator(100.0)])

    class Meta:
        verbose_name = "Product"
        verbose_name_plural = "Products"
        ordering = ['name']

    def __str__(self):
        return f"{self.product_id} | {self.name} "


class Invoice(models.Model):
    class PaymentStatus(models.TextChoices):
        SUCCESS = 'SUCCESS', 'Success'
        PENDING = 'PENDING', 'Pending'
        FAILED = 'FAILED', 'Failed'

    customer_email = models.EmailField(db_index=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    status = models.CharField(max_length=10, choices=PaymentStatus.choices, default=PaymentStatus.SUCCESS)
    
    # Aggregated fields for Page 2 calculations
    total_price_without_tax = models.FloatField(default=0.0, validators=[MinValueValidator(0.0)])
    total_tax_payable = models.FloatField(default=0.0, validators=[MinValueValidator(0.0)])
    net_price = models.FloatField(default=0.0, validators=[MinValueValidator(0.0)])
    
    # Payment details
    cash_paid = models.FloatField(default=0.0, validators=[MinValueValidator(0.0)])
    balance_payable = models.FloatField(default=0.0, validators=[MinValueValidator(0.0)])

    class Meta:
        verbose_name = "Invoice"
        verbose_name_plural = "Invoices"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.customer_email}"


class InvoiceItem(models.Model):
    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, blank=True)
    quantity = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    
    # Historical financial snapshot
    unit_price = models.FloatField(validators=[MinValueValidator(0.0)])
    purchase_price = models.FloatField(validators=[MinValueValidator(0.0)])
    tax_payable = models.FloatField(validators=[MinValueValidator(0.0)])
    total_price = models.FloatField(validators=[MinValueValidator(0.0)])

    class Meta:
        verbose_name = "Invoice Item"
        verbose_name_plural = "Invoice Items"

    def __str__(self):
        product_name = self.product.name if self.product else "Deleted Product"
        return f"{self.quantity} x {product_name}"


class Denomination(models.Model):
    class NoteValues(models.IntegerChoices):
        FIVE_HUNDRED = 500, '500'
        HUNDRED = 100, '100'
        FIFTY = 50, '50'
        TWENTY = 20, '20'
        TEN = 10, '10'
        FIVE = 5, '5'
        TWO = 2, '2'
        ONE = 1, '1'

    value = models.PositiveIntegerField(choices=NoteValues.choices, unique=True)
    count = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = "Denomination"
        verbose_name_plural = "Denominations"
        ordering = ['-value']

    def __str__(self):
        return f"{self.get_value_display()} - {self.count} available"