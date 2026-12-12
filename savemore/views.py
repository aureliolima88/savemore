from django.db.models import Q
from django.urls import reverse_lazy
from django.shortcuts import render, redirect
from django.views.generic import ListView, CreateView, UpdateView
from django.http import HttpResponse
from .models import Movement
from .forms import MovementForm
from django.contrib import messages

from .utils.currency_type import get_total
from savemore.utils.movement_filter import filter_movement

# Create your views here.

class MovementListView(ListView):
    template_name = 'savemore/home.html'
    model = Movement
    context_object_name = 'movements'

#falta fazer a pesquisa para o mes e criar um modulo separado para pesquisa
    def get_queryset(self):
        search = self.request.GET.get('pesquisa', '').strip().lower()
        my_queryset = Movement.objects.filter(owner=self.request.user).order_by('-date')
        my_filter = filter_movement(my_queryset, search)

        return my_filter
            
       

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('savemore:login')
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        search = self.request.GET.get('pesquisa', '').strip().lower()
            
        if search and not context['movements']:
            messages.warning(self.request, f'Nenhum movimento encontrado para "{search}".')

        context['search'] = search
        context['total_receita'] = get_total(context['movements'], 'RECEITA')
        context['total_despesa'] = get_total(context['movements'], 'DESPESA')
        context['total_balance'] = context['total_receita'] - context['total_despesa']
        return context
        

#Formulario para criar um novo movimento
class MovementCreateView(CreateView):
    model = Movement
    form_class = MovementForm
    template_name = 'savemore/movement_form.html'
    success_url = reverse_lazy('savemore:home')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('savemore:login')
        
        return super().dispatch(request, *args, **kwargs)


#atualizar um movimento
class MovementUpdateView(UpdateView):
    model = Movement
    form_class = MovementForm
    template_name = 'savemore/movement_form.html'
    success_url = reverse_lazy('savemore:home')

    def get_queryset(self):
        my_queryset = Movement.objects.filter(owner=self.request.user).order_by('-date')

        return my_queryset


