from django import template
from ..utils.format_currency import formatted_value

register = template.Library()

@register.filter('format_value')
def format_value(val):
    return formatted_value(val)

