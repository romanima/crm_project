"""Создание ролей и назначение прав."""

from django.db import migrations

PERMISSIONS_MAP = {
    'Операторы': ['view_lead', 'add_lead', 'change_lead', 'delete_lead'],
    'Маркетологи': [
        'view_product', 'add_product', 'change_product', 'delete_product',
        'view_advertisement', 'add_advertisement',
        'change_advertisement', 'delete_advertisement',
    ],
    'Менеджеры': [
        'view_lead',
        'view_contract', 'add_contract', 'change_contract', 'delete_contract',
        'view_customer', 'add_customer', 'change_customer', 'delete_customer',
    ],
}


def create_groups(apps, schema_editor):
    """Создаёт группы и выдаёт им права."""
    Group = apps.get_model('auth', 'Group')
    Permission = apps.get_model('auth', 'Permission')
    for name, codenames in PERMISSIONS_MAP.items():
        group, _ = Group.objects.get_or_create(name=name)
        for codename in codenames:
            permission = Permission.objects.filter(codename=codename).first()
            if permission:
                group.permissions.add(permission)


class Migration(migrations.Migration):

    dependencies = [
        ('crm', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_groups),
    ]
