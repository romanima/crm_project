from django.contrib import admin

from .models import Contract


@admin.register(Contract)
class ContractAdmin(admin.ModelAdmin):
    list_display = ('number', 'customer', 'product', 'amount', 'created_at')
    search_fields = ('number', 'customer__name')
    list_filter = ('created_at',)
