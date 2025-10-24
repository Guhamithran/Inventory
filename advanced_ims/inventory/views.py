from django.shortcuts import render
from django.db.models import F # <--- Needed for comparing fields (current_stock <= reorder_level)
from decimal import Decimal
from .models import InventoryItem # Make sure you have this model imported

def dashboard(request):
    # 1. Fetch ALL inventory items
    all_items = InventoryItem.objects.all()

    # 2. CALCULATE METRICS
    total_items = all_items.count() # Counts the number of unique items
    
    # Calculate total value (using a generator expression for efficiency)
    total_value = sum(item.current_stock * item.unit_price for item in all_items)
    
    # Filter for low stock (stock <= reorder_level, but not zero)
    low_stock_items = all_items.filter(current_stock__lte=F('reorder_level')).exclude(current_stock=0)
    
    # Filter for out of stock (stock is exactly zero)
    out_of_stock_items = all_items.filter(current_stock=0)

    # 3. Prepare the context dictionary
    context = {
        'total_items': total_items, # <--- DEFINED HERE
        'total_inventory_value': f"{total_value:,.2f}", # <--- DEFINED HERE
        'low_stock_items': low_stock_items[:10],
        'low_stock_count': low_stock_items.count(),
        'out_of_stock_count': out_of_stock_items.count(),
    }
    
    return render(request, 'inventory/dashboard.html', context)

def item_list(request):
    # This view is correct as you posted it
    items = InventoryItem.objects.all().order_by('name')
    context = {
        'items': items
    }
    return render(request, 'inventory/item_list.html', context)