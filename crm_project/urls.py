from django.contrib import admin
from django.urls import path, include
from crm_project.views import IndexView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('', IndexView.as_view(), name='index'),
    path('products/', include('products.urls')),
    path('customers/', include('customers.urls')),
    path('leads/', include('leads.urls')),
    path('contracts/', include('contracts.urls')),
    path('ads/', include('advertisements.urls')),
    path('properties/', include('properties.urls')),
]
