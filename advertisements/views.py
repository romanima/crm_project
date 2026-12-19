from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.db.models import Count, Sum

from crm_project.roles import marketer_required
from contracts.models import Contract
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
class AdvertisementStatisticView(LoginRequiredMixin, ListView):
    model = Advertisement
    template_name = 'ads/ads-statistic.html'
    context_object_name = 'statistics'

    def get_queryset(self):
        # один запрос вместо N+1: счётчики и суммы считаются аннотациями
        return Advertisement.objects.annotate(
            leads_count=Count('lead', distinct=True),
            customers_count=Count('customer', distinct=True),
            contracts_sum=Sum('customer__contract__amount'),
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        for ad in context['statistics']:
            ad.profit = (round(float(ad.contracts_sum or 0) / float(ad.budget), 2)
                         if ad.budget else None)
        return context
