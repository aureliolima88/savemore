import locale

#formatar o preço

def formatted_value(val, user_locale= 'pt_PT.UTF-8'):
    try:
        locale.setlocale(locale.LC_ALL, user_locale)

    except locale.Error:
        locale.setlocale(locale.LC_ALL, 'pt_PT.UTF-8')

    if val is None:
        return ""
    
    try:
        val = float(val)
    except (ValueError, TypeError):
        return val
    
    return locale.currency(val, grouping=True)

