from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from crm_project.roles import manager_required
from .models import Contract


@manager_required
class ContractListView(ListView):
    model = Contract
    template_name = 'contracts/contracts-list.html'
    context_object_name = 'contracts'


@manager_required
class ContractDetailView(DetailView):
    model = Contract
    template_name = 'contracts/contracts-detail.html'
    context_object_name = 'contract'


@manager_required
class ContractCreateView(CreateView):
    model = Contract
    fields = '__all__'
    template_name = 'contracts/contracts-create.html'
    success_url = reverse_lazy('contracts-list')


@manager_required
class ContractUpdateView(UpdateView):
    model = Contract
    fields = '__all__'
    template_name = 'contracts/contracts-edit.html'
    success_url = reverse_lazy('contracts-list')


@manager_required
class ContractDeleteView(DeleteView):
    model = Contract
    template_name = 'contracts/contracts-delete.html'
    success_url = reverse_lazy('contracts-list')
