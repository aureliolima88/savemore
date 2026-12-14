from django.db.models import Q

MONTHS = {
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

def _parse_month(value: str):
    if value in MONTHS:
        return MONTHS[value]
    if value.isdigit():
        num = int(value)
        if 1 <= num <= 12:
            return num
    return None

def filter_movement(queryset, search):
    search=(search or '').strip().lower()
    month_num = _parse_month(search)
    if search in ('receita', 'receitas'):
        return queryset.filter(Q(type='RECEITA'))

    if search in ('despesa', 'despesas'):
        return queryset.filter(Q(type='DESPESA'))

    if month_num is not None:
        return queryset.filter(Q(date__month=month_num))

    if len(search)==4 and search.isdigit():
        year = int(search)
        return queryset.filter(Q(date__year=year))


    return queryset.filter(Q(description__icontains=search))