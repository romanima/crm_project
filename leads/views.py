from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from crm_project.roles import operator_required, manager_required
from customers.models import Customer
from .models import Lead


@operator_required
class LeadListView(ListView):
    model = Lead
    template_name = 'leads/leads-list.html'
    context_object_name = 'leads'


@operator_required
class LeadDetailView(DetailView):
    model = Lead
    template_name = 'leads/leads-detail.html'
    context_object_name = 'lead'


@operator_required
class LeadCreateView(CreateView):
    model = Lead
    fields = '__all__'
    template_name = 'leads/leads-create.html'
    success_url = reverse_lazy('leads-list')


@operator_required
class LeadUpdateView(UpdateView):
    model = Lead
    fields = '__all__'
    template_name = 'leads/leads-edit.html'
    success_url = reverse_lazy('leads-list')


@operator_required
class LeadDeleteView(DeleteView):
    model = Lead
    template_name = 'leads/leads-delete.html'
    success_url = reverse_lazy('leads-list')


@login_required
@require_POST
def convert_lead(request, pk):
    lead = get_object_or_404(Lead, pk=pk)
    customer, created = Customer.objects.get_or_create(
        name=lead.name,
        defaults={'phone': lead.phone, 'email': lead.email},
    )
    if created:
        lead.status = 'converted'
        lead.save()
        messages.success(request, 'Лид конвертирован в клиента')
    else:
        messages.info(request, 'Клиент с таким именем уже существует')
    return redirect('customers-list')
