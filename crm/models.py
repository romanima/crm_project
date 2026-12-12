"""Модели CRM-системы."""

from django.db import models


class Product(models.Model):
    """Услуга, предоставляемая компанией."""

    name = models.CharField('Название', max_length=200, unique=True)
    description = models.TextField('Описание', blank=True)
    cost = models.DecimalField('Стоимость', max_digits=12, decimal_places=2)

    def __str__(self):
        return self.name


class Advertisement(models.Model):
    """Рекламная кампания."""

    name = models.CharField('Название кампании', max_length=200, unique=True)
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, verbose_name='Рекламируемая услуга',
    )
    channel = models.CharField('Канал продвижения', max_length=100)
    budget = models.DecimalField('Бюджет', max_digits=12, decimal_places=2)

    def __str__(self):
        return self.name


class Lead(models.Model):
    """Потенциальный клиент, привлечённый рекламной кампанией."""

    last_name = models.CharField('Фамилия', max_length=100)
    first_name = models.CharField('Имя', max_length=100)
    phone = models.CharField('Телефон', max_length=30)
    email = models.EmailField('Email')
    advertisement = models.ForeignKey(
        Advertisement, on_delete=models.CASCADE,
        verbose_name='Рекламная кампания', related_name='leads',
    )

    def __str__(self):
        return f'{self.last_name} {self.first_name}'


class Contract(models.Model):
    """Контракт на оказание услуги."""

    name = models.CharField('Название контракта', max_length=200, unique=True)
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, verbose_name='Услуга',
    )
    document = models.FileField('Документ', upload_to='contracts/')
    start_date = models.DateField('Дата заключения')
    end_date = models.DateField('Действует до')
    cost = models.DecimalField('Сумма', max_digits=12, decimal_places=2)

    def __str__(self):
        return self.name


class Customer(models.Model):
    """Активный клиент — лид, переведённый по контракту."""

    lead = models.OneToOneField(
        Lead, on_delete=models.CASCADE, verbose_name='Потенциальный клиент',
        related_name='customer',
    )
    contract = models.OneToOneField(
        Contract, on_delete=models.CASCADE, verbose_name='Контракт',
    )

    def __str__(self):
        return self.lead.__str__()
