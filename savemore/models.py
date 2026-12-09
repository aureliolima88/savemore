from django.db import models
from django.utils import timezone
from django.conf import settings

from .utils.format_currency import formatted_value

# Create your models here.

class Movement(models.Model):
    class Meta:
        verbose_name = 'Movimento'
        verbose_name_plural = 'Movimentos'

    TYPE_CHOICES = [
        ('RECEITA', 'Receita'),
        ('DESPESA', 'Despesa')
    ]

    type = models.CharField(max_length=10, choices=TYPE_CHOICES, default='RECEITA', verbose_name='Tipo')
    description = models.CharField(max_length=255, verbose_name='Descrição')
    value = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Valor')
    date = models.DateField(default=timezone.localdate, verbose_name='Data')
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name='Usuário')

    def __str__(self):
        return self.description

    def get_format_value(self):
        return formatted_value(self.value)
    get_format_value.short_description = 'Valor'
