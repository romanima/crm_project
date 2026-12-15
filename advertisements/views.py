from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.db.models import Count

from crm_project.roles import marketer_required
from .models import Advertisement


@marketer_required
class AdvertisementListView(ListView):
    model = Advertisement
    template_name = 'ads/ads-list.html'
    context_object_name = 'advertisements'


@marketer_required
class AdvertisementDetailView(DetailView):
    model = Advertisement
    template_name = 'ads/ads-detail.html'
    context_object_name = 'advertisement'


@marketer_required
class AdvertisementCreateView(CreateView):
    model = Advertisement
    fields = '__all__'
    template_name = 'ads/ads-create.html'
    success_url = reverse_lazy('ads-list')


@marketer_required
class AdvertisementUpdateView(UpdateView):
    model = Advertisement
    fields = '__all__'
    template_name = 'ads/ads-edit.html'
    success_url = reverse_lazy('ads-list')


@marketer_required
class AdvertisementDeleteView(DeleteView):
    model = Advertisement
    template_name = 'ads/ads-delete.html'
    success_url = reverse_lazy('ads-list')


@marketer_required
class AdvertisementStatisticView(ListView):
    model = Advertisement
    template_name = 'ads/ads-statistic.html'
    context_object_name = 'statistics'
