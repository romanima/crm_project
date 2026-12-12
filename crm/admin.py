"""Административная панель."""

from django.contrib import admin

from crm.models import Advertisement, Contract, Customer, Lead, Product

admin.site.register(Product)
admin.site.register(Advertisement)
admin.site.register(Lead)
admin.site.register(Contract)
admin.site.register(Customer)
