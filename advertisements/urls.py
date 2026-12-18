from django.urls import path
from . import views

#app_name = 'ads'

urlpatterns = [
    path('', views.AdvertisementListView.as_view(), name='ads-list'),
    path('new/', views.AdvertisementCreateView.as_view(), name='ads-create'),
    path('statistic/', views.AdvertisementStatisticView.as_view(), name='ads-statistic'),
    path('<int:pk>/', views.AdvertisementDetailView.as_view(), name='ads-detail'),
    path('<int:pk>/edit/', views.AdvertisementUpdateView.as_view(), name='ads-edit'),
    path('<int:pk>/delete/', views.AdvertisementDeleteView.as_view(), name='ads-delete'),
]
