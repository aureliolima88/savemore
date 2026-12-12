from django.db.models import Q
from savemore.models import Movement

month = {
    'janeiro': 1,
    'fevereiro': 2,
    'março': 3,
    'abril': 4,
    'maio': 5,
    'junho': 6,
    'julho': 7,
    'agosto': 8,
    'setembro': 9,
    'outubro': 10,
    'novembro': 11,
    'dezembro': 12,
}

def filter_movement(queryset, search):
    search=(search or '').strip().lower()
    if search in ('receita', 'receitas'):
        queryset= queryset.filter(Q(type='RECEITA'))

    elif search in ('despesa', 'despesas'):
        queryset= queryset.filter(Q(type='DESPESA'))

    elif search in month:
        queryset= queryset.filter(Q(date__month=month[search]))

    elif search:
        queryset= queryset.filter(Q(description__icontains=search))

    return queryset