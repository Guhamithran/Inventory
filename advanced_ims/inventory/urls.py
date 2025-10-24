# inventory/urls.py (UPDATED)
from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'), 
    path('inventory/', views.item_list, name='item_list'), # NEW URL
]