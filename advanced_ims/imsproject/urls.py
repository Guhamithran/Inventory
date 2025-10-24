# imsproject/urls.py (CORRECT CODE)
from django.contrib import admin
from django.urls import path, include # Note: NO 'views' import here!

urlpatterns = [
    path('admin/', admin.site.urls),
    # This line includes the inventory app's url patterns
    path('', include('inventory.urls')), 
]