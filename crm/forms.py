"""Формы CRM-системы."""

from django import forms

from crm.models import Contract, Customer


class CustomerForm(forms.ModelForm):
    """Форма перевода лида в активного клиента."""

    class Meta:
        model = Customer
        fields = ['contract']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['contract'].queryset = Contract.objects.filter(
            customer__isnull=True,
        )
        self.fields['contract'].required = False
