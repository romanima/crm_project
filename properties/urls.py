from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.PropertyListView.as_view(), name='properties-list'),
    path('new/', views.PropertyCreateView.as_view(), name='properties-create'),
    path('<int:pk>/', views.PropertyDetailView.as_view(), name='properties-detail'),
    path('<int:pk>/edit/', views.PropertyUpdateView.as_view(), name='properties-edit'),
    path('<int:pk>/delete/', views.PropertyDeleteView.as_view(), name='properties-delete'),
]
