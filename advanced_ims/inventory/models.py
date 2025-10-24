# inventory/models.py
from django.db import models
from decimal import Decimal

class Supplier(models.Model):
    name = models.CharField(max_length=100, unique=True)
    contact_person = models.CharField(max_length=100, blank=True, null=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)

    def __str__(self):
        return self.name

class InventoryItem(models.Model):
    STATUS_CHOICES = [
        ('IN_STOCK', 'In Stock'),
        ('LOW', 'Low Stock'),
        ('OUT', 'Out of Stock'),
    ]

    sku = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    current_stock = models.IntegerField(default=0)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    reorder_level = models.IntegerField(default=10) # Low stock threshold
    supplier = models.ForeignKey(Supplier, on_delete=models.SET_NULL, null=True, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='IN_STOCK')

    def save(self, *args, **kwargs):
        # Auto-update status based on current_stock and reorder_level
        if self.current_stock <= 0:
            self.status = 'OUT'
        elif self.current_stock <= self.reorder_level:
            self.status = 'LOW'
        else:
            self.status = 'IN_STOCK'
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.sku})"

class Transaction(models.Model):
    TRANSACTION_TYPES = [
        ('IN', 'Stock In (Purchase)'),
        ('OUT', 'Stock Out (Sale)'),
    ]

    item = models.ForeignKey(InventoryItem, on_delete=models.PROTECT)
    transaction_type = models.CharField(max_length=3, choices=TRANSACTION_TYPES)
    quantity = models.IntegerField()
    timestamp = models.DateTimeField(auto_now_add=True)
    remarks = models.TextField(blank=True)

    def save(self, *args, **kwargs):
        # Update stock level when a transaction is saved
        if self.transaction_type == 'IN':
            self.item.current_stock += self.quantity
        elif self.transaction_type == 'OUT':
            if self.quantity > self.item.current_stock:
                # Prevent negative stock transactions
                raise ValueError("Cannot process transaction: Stock quantity is insufficient.")
            self.item.current_stock -= self.quantity

        self.item.save() # Triggers the status update logic in InventoryItem.save()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.transaction_type} {self.quantity} of {self.item.name} on {self.timestamp.date()}"