from django.db import models
from django.conf import settings

from customers.models import Customer
from products.models import Product


class Contract(models.Model):
    number = models.CharField('Номер', max_length=50, unique=True)
    customer = models.ForeignKey(
        Customer, on_delete=models.PROTECT,
        verbose_name='Клиент', related_name='contracts',
    )
    product = models.ForeignKey(
        Product, on_delete=models.PROTECT,
        verbose_name='Продукт', related_name='contracts',
    )
    amount = models.DecimalField('Сумма', max_digits=12, decimal_places=2)
    document = models.FileField(
        'Документ', upload_to='contracts/%Y/%m/', blank=True
    )
    created_at = models.DateTimeField('Создан', auto_now_add=True)

    class Meta:
        verbose_name = 'Контракт'
        verbose_name_plural = 'Контракты'
        ordering = ['-created_at']

    def __str__(self):
        return self.number
