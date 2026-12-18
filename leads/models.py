from django.db import models
from django.conf import settings


class Lead(models.Model):
    STATUS_NEW = 'new'
    STATUS_CONVERTED = 'converted'
    STATUS_REFUSED = 'refused'

    STATUS_CHOICES = [
        (STATUS_NEW, 'Новый'),
        (STATUS_CONVERTED, 'Переведён в клиента'),
        (STATUS_REFUSED, 'Отказ'),
    ]

    name = models.CharField('ФИО', max_length=200)
    phone = models.CharField('Телефон', max_length=20)
    email = models.EmailField('Email', blank=True)
    source = models.CharField('Источник', max_length=200, blank=True)
    comment = models.TextField('Комментарий', blank=True)
    advertisement = models.ForeignKey(
        'advertisements.Advertisement',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='Объявление',
        related_name='leads',
    )
    status = models.CharField(
        'Статус', max_length=20, choices=STATUS_CHOICES, default=STATUS_NEW
    )
    operator = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='Оператор',
        related_name='leads',
    )
    created_at = models.DateTimeField('Создан', auto_now_add=True)

    class Meta:
        verbose_name = 'Лид'
        verbose_name_plural = 'Лиды'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} ({self.phone})'
