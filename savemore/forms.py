from django import forms
from django.utils import timezone
from .models import Movement



class MovementForm(forms.ModelForm):
    class Meta:
       model = Movement
       fields = ['description', 'value', 'date', 'type']
       widgets = {
        'date': forms.DateInput(attrs={'type': 'date'}),
    }

    # def __init__(self, *args, **kwargs):
    #     super().__init__(*args, **kwargs)
    #     if not self.instance.pk and not self.initial.get('date'):
    #         self.fields['date'].initial = timezone.localdate()