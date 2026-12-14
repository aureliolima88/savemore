from django import template
from datetime import date, datetime

register = template.Library()

MONTH_NAMES = {
    1: 'janeiro',
    2: 'fevereiro',
    3: 'março',
    4: 'abril',
    5: 'maio',
    6: 'junho',
    7: 'julho',
    8: 'agosto',
    9: 'setembro',
    10: 'outubro',
    11: 'novembro',
    12: 'dezembro',
}

@register.filter
def month_name(value):
    if value is None or value=='':
        return ''

    if isinstance(value, (date, datetime)):
        month_num = value.month
    else:
        try:
            month_num = int(value)
        except(ValueError, TypeError):
            return str(value)

    return MONTH_NAMES.get(month_num, '')