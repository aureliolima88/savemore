from django.contrib import admin
from .models import Movement

# Register your models here.
@admin.register(Movement)
class MovementAdmin(admin.ModelAdmin):
    list_display = ('description', 'get_format_value', 'date', 'type')
    list_filter = ('type', 'date')
    search_fields = ('description', 'type', 'date')
    ordering = ('-date',)