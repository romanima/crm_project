from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from crm_project.roles import manager_required
from .models import Customer


@manager_required
class CustomerListView(ListView):
    model = Customer
    template_name = 'customers/customers-list.html'
    context_object_name = 'customers'


@manager_required
class CustomerDetailView(DetailView):
    model = Customer
    template_name = 'customers/customers-detail.html'
    context_object_name = 'customer'


@manager_required
class CustomerCreateView(CreateView):
    model = Customer
    fields = '__all__'
    template_name = 'customers/customers-create.html'
    success_url = reverse_lazy('customers-list')


@manager_required
class CustomerUpdateView(UpdateView):
    model = Customer
    fields = '__all__'
    template_name = 'customers/customers-edit.html'
    success_url = reverse_lazy('customers-list')


@manager_required
class CustomerDeleteView(DeleteView):
    model = Customer
    template_name = 'customers/customers-delete.html'
    success_url = reverse_lazy('customers-list')
