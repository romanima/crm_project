from django.contrib import admin

from .models import Lead


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'source', 'status', 'operator', 'created_at')
    list_filter = ('status',)
    search_fields = ('name', 'phone')
