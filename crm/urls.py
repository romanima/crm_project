"""Маршруты CRM."""

from django.urls import path

from crm import views

urlpatterns = [
    path('', views.StatisticsView.as_view(), name='statistics'),

    path('products/', views.ProductListView.as_view(), name='product-list'),
    path('products/new/', views.ProductCreateView.as_view(), name='product-create'),
    path('products/<int:pk>/', views.ProductDetailView.as_view(), name='product-detail'),
    path('products/<int:pk>/edit/', views.ProductUpdateView.as_view(), name='product-update'),
    path('products/<int:pk>/delete/', views.ProductDeleteView.as_view(), name='product-delete'),

    path('ads/', views.AdvertisementListView.as_view(), name='advertisement-list'),
    path('ads/new/', views.AdvertisementCreateView.as_view(), name='advertisement-create'),
    path('ads/<int:pk>/', views.AdvertisementDetailView.as_view(), name='advertisement-detail'),
    path('ads/<int:pk>/edit/', views.AdvertisementUpdateView.as_view(), name='advertisement-update'),
    path('ads/<int:pk>/delete/', views.AdvertisementDeleteView.as_view(), name='advertisement-delete'),

    path('leads/', views.LeadListView.as_view(), name='lead-list'),
    path('leads/new/', views.LeadCreateView.as_view(), name='lead-create'),
    path('leads/<int:pk>/', views.LeadDetailView.as_view(), name='lead-detail'),
    path('leads/<int:pk>/edit/', views.LeadUpdateView.as_view(), name='lead-update'),
    path('leads/<int:pk>/delete/', views.LeadDeleteView.as_view(), name='lead-delete'),

    path('contracts/', views.ContractListView.as_view(), name='contract-list'),
    path('contracts/new/', views.ContractCreateView.as_view(), name='contract-create'),
    path('contracts/<int:pk>/', views.ContractDetailView.as_view(), name='contract-detail'),
    path('contracts/<int:pk>/edit/', views.ContractUpdateView.as_view(), name='contract-update'),
    path('contracts/<int:pk>/delete/', views.ContractDeleteView.as_view(), name='contract-delete'),

    path('customers/', views.CustomerListView.as_view(), name='customer-list'),
    path('customers/new/<int:lead_pk>/', views.CustomerCreateView.as_view(), name='customer-create'),
    path('customers/<int:pk>/', views.CustomerDetailView.as_view(), name='customer-detail'),
    path('customers/<int:pk>/edit/', views.CustomerUpdateView.as_view(), name='customer-update'),
    path('customers/<int:pk>/delete/', views.CustomerDeleteView.as_view(), name='customer-delete'),
]
