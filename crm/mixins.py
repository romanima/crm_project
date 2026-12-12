"""Миксины разграничения доступа по правам."""

from django.contrib.auth.mixins import PermissionRequiredMixin
from django.views.generic.edit import DeleteView, UpdateView


class RoleRequiredMixin(PermissionRequiredMixin):
    """Подбирает право по типу запроса и классу представления."""

    def get_permission_required(self):
        model_name = self.model._meta.model_name
        if self.request.method == 'GET' and not isinstance(self, DeleteView):
            return (f'crm.view_{model_name}',)
        if isinstance(self, DeleteView):
            return (f'crm.delete_{model_name}',)
        if isinstance(self, UpdateView):
            return (f'crm.change_{model_name}',)
        return (f'crm.add_{model_name}',)
