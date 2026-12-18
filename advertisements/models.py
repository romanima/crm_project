from django.db import models
from django.conf import settings

from products.models import Product


class Advertisement(models.Model):
    title = models.CharField('Заголовок', max_length=200)
    description = models.TextField('Описание', blank=True)
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE,
        verbose_name='Продукт', related_name='advertisements',
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        verbose_name='Автор',
        related_name='advertisements',
    )
    active = models.BooleanField('Активно', default=True)
    created_at = models.DateTimeField('Создано', auto_now_add=True)
    updated_at = models.DateTimeField('Обновлено', auto_now=True)
    budget = models.DecimalField('Затраты', max_digits=12, decimal_places=2, default=0)


    class Meta:
        verbose_name = 'Объявление'
        verbose_name_plural = 'Объявления'
        ordering = ['-created_at']

    def __str__(self):
        return self.title
