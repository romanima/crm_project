from django.db import models


class Customer(models.Model):
    name = models.CharField('ФИО', max_length=200)
    phone = models.CharField('Телефон', max_length=20)
    email = models.EmailField('Email', blank=True)
    comment = models.TextField('Комментарий', blank=True)
    created_at = models.DateTimeField('Создан', auto_now_add=True)
    advertisement = models.ForeignKey(
        'advertisements.Advertisement',
        on_delete=models.SET_NULL,
        null=True, blank=True,
        verbose_name='Пришёл с объявления',
        related_name='customers',
    )

    class Meta:
        verbose_name = 'Клиент'
        verbose_name_plural = 'Клиенты'

    def __str__(self):
        return self.name
