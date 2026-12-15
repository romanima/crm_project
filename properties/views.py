from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView, DeleteView,
)
from django.urls import reverse_lazy

from crm_project.roles import marketer_required
from .models import Property


@marketer_required
class PropertyListView(ListView):
    model = Property
    template_name = 'properties/list.html'
    context_object_name = 'properties'


@marketer_required
class PropertyDetailView(DetailView):
    model = Property
    template_name = 'properties/detail.html'


@marketer_required
class PropertyCreateView(CreateView):
    model = Property
    fields = '__all__'
    template_name = 'properties/form.html'
    success_url = reverse_lazy('properties:list')


@marketer_required
class PropertyUpdateView(UpdateView):
    model = Property
    fields = '__all__'
    template_name = 'properties/form.html'
    success_url = reverse_lazy('properties:list')


@marketer_required
class PropertyDeleteView(DeleteView):
    model = Property
    template_name = 'properties/confirm_delete.html'
    success_url = reverse_lazy('properties:list')
