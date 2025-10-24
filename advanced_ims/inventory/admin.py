# inventory/admin.py
from django.contrib import admin
from .models import Supplier, InventoryItem, Transaction

class InventoryItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'sku', 'current_stock', 'unit_price', 'reorder_level', 'status')
    list_filter = ('status', 'supplier')
    search_fields = ('name', 'sku')
    # Fields that cannot be directly manipulated in the Item form, 
    # as they are calculated by Transaction.save()
    readonly_fields = ('status', 'current_stock',) 

class TransactionAdmin(admin.ModelAdmin):
    list_display = ('item', 'transaction_type', 'quantity', 'timestamp')
    list_filter = ('transaction_type',)
    date_hierarchy = 'timestamp'
    actions = None

admin.site.register(Supplier)
admin.site.register(InventoryItem, InventoryItemAdmin)
admin.site.register(Transaction, TransactionAdmin)