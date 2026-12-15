from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from crm_project.roles import marketer_required
from .models import Product


@marketer_required
class ProductListView(ListView):
    model = Product
    template_name = 'products/products-list.html'
    context_object_name = 'products'


@marketer_required
class ProductDetailView(DetailView):
    model = Product
    template_name = 'products/products-detail.html'
    context_object_name = 'product'


@marketer_required
class ProductCreateView(CreateView):
    model = Product
    fields = '__all__'
    template_name = 'products/products-create.html'
    success_url = reverse_lazy('products-list')


@marketer_required
class ProductUpdateView(UpdateView):
    model = Product
    fields = '__all__'
    template_name = 'products/products-edit.html'
    success_url = reverse_lazy('products-list')


@marketer_required
class ProductDeleteView(DeleteView):
    model = Product
    template_name = 'products/products-delete.html'
    success_url = reverse_lazy('products-list')
