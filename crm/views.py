"""Представления CRM-системы."""

from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count, Sum
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView, DeleteView, DetailView, ListView, UpdateView,
)

from crm.forms import CustomerForm
from crm.mixins import RoleRequiredMixin
from crm.models import Advertisement, Contract, Customer, Lead, Product

# --- Услуги ---


class ProductListView(RoleRequiredMixin, ListView):
    """Список услуг."""

    model = Product
    context_object_name = 'products'
    template_name = 'products/products-list.html'


class ProductDetailView(RoleRequiredMixin, DetailView):
    """Детальная страница услуги."""

    model = Product
    template_name = 'products/products-detail.html'


class ProductCreateView(RoleRequiredMixin, CreateView):
    """Создание услуги."""

    model = Product
    fields = ['name', 'description', 'cost']
    template_name = 'products/products-create.html'
    success_url = reverse_lazy('product-list')


class ProductUpdateView(RoleRequiredMixin, UpdateView):
    """Редактирование услуги."""

    model = Product
    fields = ['name', 'description', 'cost']
    template_name = 'products/products-edit.html'
    success_url = reverse_lazy('product-list')


class ProductDeleteView(RoleRequiredMixin, DeleteView):
    """Удаление услуги."""

    model = Product
    template_name = 'products/products-delete.html'
    success_url = reverse_lazy('product-list')


# --- Рекламные кампании ---


class AdvertisementListView(RoleRequiredMixin, ListView):
    """Список рекламных кампаний."""

    model = Advertisement
    context_object_name = 'ads'
    template_name = 'ads/ads-list.html'


class AdvertisementDetailView(RoleRequiredMixin, DetailView):
    """Детальная страница кампании."""

    model = Advertisement
    template_name = 'ads/ads-detail.html'


class AdvertisementCreateView(RoleRequiredMixin, CreateView):
    """Создание кампании."""

    model = Advertisement
    fields = ['name', 'product', 'channel', 'budget']
    template_name = 'ads/ads-create.html'
    success_url = reverse_lazy('advertisement-list')


class AdvertisementUpdateView(RoleRequiredMixin, UpdateView):
    """Редактирование кампании."""

    model = Advertisement
    fields = ['name', 'product', 'channel', 'budget']
    template_name = 'ads/ads-edit.html'
    success_url = reverse_lazy('advertisement-list')


class AdvertisementDeleteView(RoleRequiredMixin, DeleteView):
    """Удаление кампании."""

    model = Advertisement
    template_name = 'ads/ads-delete.html'
    success_url = reverse_lazy('advertisement-list')


# --- Потенциальные клиенты ---


class LeadListView(RoleRequiredMixin, ListView):
    """Список потенциальных клиентов."""

    model = Lead
    context_object_name = 'leads'
    template_name = 'leads/leads-list.html'


class LeadDetailView(RoleRequiredMixin, DetailView):
    """Детальная страница лида."""

    model = Lead
    template_name = 'leads/leads-detail.html'


class LeadCreateView(RoleRequiredMixin, CreateView):
    """Создание лида."""

    model = Lead
    fields = ['last_name', 'first_name', 'phone', 'email', 'advertisement']
    template_name = 'leads/leads-create.html'
    success_url = reverse_lazy('lead-list')


class LeadUpdateView(RoleRequiredMixin, UpdateView):
    """Редактирование лида."""

    model = Lead
    fields = ['last_name', 'first_name', 'phone', 'email', 'advertisement']
    template_name = 'leads/leads-edit.html'
    success_url = reverse_lazy('lead-list')


class LeadDeleteView(RoleRequiredMixin, DeleteView):
    """Удаление лида."""

    model = Lead
    template_name = 'leads/leads-delete.html'
    success_url = reverse_lazy('lead-list')


# --- Контракты ---


class ContractListView(RoleRequiredMixin, ListView):
    """Список контрактов."""

    model = Contract
    context_object_name = 'contracts'
    template_name = 'contracts/contracts-list.html'


class ContractDetailView(RoleRequiredMixin, DetailView):
    """Детальная страница контракта."""

    model = Contract
    template_name = 'contracts/contracts-detail.html'


class ContractCreateView(RoleRequiredMixin, CreateView):
    """Создание контракта."""

    model = Contract
    fields = ['name', 'product', 'document', 'start_date', 'end_date', 'cost']
    template_name = 'contracts/contracts-create.html'
    success_url = reverse_lazy('contract-list')


class ContractUpdateView(RoleRequiredMixin, UpdateView):
    """Редактирование контракта."""

    model = Contract
    fields = ['name', 'product', 'document', 'start_date', 'end_date', 'cost']
    template_name = 'contracts/contracts-edit.html'
    success_url = reverse_lazy('contract-list')


class ContractDeleteView(RoleRequiredMixin, DeleteView):
    """Удаление контракта."""

    model = Contract
    template_name = 'contracts/contracts-delete.html'
    success_url = reverse_lazy('contract-list')


# --- Активные клиенты ---


class CustomerListView(RoleRequiredMixin, ListView):
    """Список активных клиентов."""

    model = Customer
    context_object_name = 'customers'
    template_name = 'customers/customers-list.html'


class CustomerDetailView(RoleRequiredMixin, DetailView):
    """Детальная страница активного клиента."""

    model = Customer
    template_name = 'customers/customers-detail.html'


class CustomerUpdateView(RoleRequiredMixin, UpdateView):
    """Редактирование активного клиента."""

    model = Customer
    fields = ['contract']
    template_name = 'customers/customers-edit.html'
    success_url = reverse_lazy('customer-list')


class CustomerDeleteView(RoleRequiredMixin, DeleteView):
    """Удаление активного клиента."""

    model = Customer
    template_name = 'customers/customers-delete.html'
    success_url = reverse_lazy('customer-list')


class CustomerCreateView(RoleRequiredMixin, CreateView):
    """Перевод потенциального клиента в активного."""

    model = Customer
    form_class = CustomerForm
    template_name = 'customers/customers-create.html'
    success_url = reverse_lazy('customer-list')

    def get_initial(self):
        initial = super().get_initial()
        initial['lead'] = self.kwargs['lead_pk']
        return initial

    def form_valid(self, form):
        form.instance.lead_id = self.kwargs['lead_pk']
        return super().form_valid(form)


# --- Статистика ---


class StatisticsView(LoginRequiredMixin, ListView):
    """Статистика успешности рекламных кампаний."""

    template_name = 'statistics.html'
    context_object_name = 'ads'

    def get_queryset(self):
        campaigns = Advertisement.objects.annotate(
            leads_count=Count('leads', distinct=True),
            customers_count=Count('leads__customer', distinct=True),
            revenue=Sum('leads__customer__contract__cost'),
        )
        result = list(campaigns)
        for campaign in result:
            campaign.revenue = campaign.revenue or 0
            if campaign.budget:
                campaign.ratio = campaign.revenue / campaign.budget
            else:
                campaign.ratio = None
        return result
