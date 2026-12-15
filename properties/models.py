from django.db import models


class Property(models.Model):
    STATUS_NEW = 'new'
    STATUS_ACTIVE = 'active'
    STATUS_SOLD = 'sold'

    STATUS_CHOICES = [
        (STATUS_NEW, 'Новый'),
        (STATUS_ACTIVE, 'В работе'),
        (STATUS_SOLD, 'Продан'),
    ]

    title = models.CharField('Название', max_length=200)
    description = models.TextField('Описание', blank=True)
    address = models.CharField('Адрес', max_length=255)
    price = models.DecimalField('Цена', max_digits=12, decimal_places=2)
    rooms = models.PositiveIntegerField('Комнат', default=1)
    area = models.DecimalField('Площадь, м²', max_digits=7, decimal_places=2)
    status = models.CharField(
        'Статус', max_length=20, choices=STATUS_CHOICES, default=STATUS_NEW
    )
    created_at = models.DateTimeField('Создано', auto_now_add=True)
    updated_at = models.DateTimeField('Обновлено', auto_now=True)

    class Meta:
        verbose_name = 'Объект недвижимости'
        verbose_name_plural = 'Объекты недвижимости'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.title} ({self.address})'
