from decimal import Decimal
from django.db.models import Sum

def get_total(queryset, movement_type):
    total = queryset.filter(type=movement_type).aggregate(total=Sum('value'))['total'] or Decimal('0.00')
    return total
    
