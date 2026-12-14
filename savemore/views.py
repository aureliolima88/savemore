from django.db.models import Q
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.shortcuts import render, redirect
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.http import HttpResponse
from .models import Movement
from .forms import MovementForm
from django.contrib import messages

from .utils.currency_type import get_total
from savemore.utils.movement_filter import filter_movement

# Create your views here.

#lista os movimentos e apresenta o total e valores
class MovementListView(ListView):
    template_name = 'savemore/home.html'
    model = Movement
    context_object_name = 'movements'
    paginate_by = 10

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
        my_queryset = Movement.objects.filter(owner=self.request.user).order_by('-date')
        filtered_qs = self.object_list # type: ignore
            
        if search and not filtered_qs.exists():
            messages.warning(self.request, f'Nenhum movimento encontrado para "{search}".')

        year = Movement.objects.filter(owner=self.request.user).dates('date', 'year', order='DESC')

        filter_year = [y.year for y in year]
        
        total_receita = get_total(filtered_qs, 'RECEITA')
        total_despesa = get_total(filtered_qs, 'DESPESA')

        context['years'] = filter_year
        context['search'] = search
        context['total_receita'] = total_receita
        context['total_despesa'] = total_despesa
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
class MovementUpdateView(LoginRequiredMixin, UpdateView):
    model = Movement
    form_class = MovementForm
    template_name = 'savemore/movement_form.html'
    success_url = reverse_lazy('savemore:home')
    context_object_name = 'update'

    def get_queryset(self):
        my_queryset = Movement.objects.filter(owner=self.request.user)
        return my_queryset


class MovementDeleteView(LoginRequiredMixin, DeleteView):
    model = Movement
    success_url = reverse_lazy('savemore:home')

    def get_queryset(self):
        my_queryset = Movement.objects.filter(owner=self.request.user)
        return my_queryset

    def get(self, request, *args, **kwargs):
        return redirect('savemore:home')