from django.urls import path
from . import views

#view do login nativa do Django
#O LogoutView nativo do Django só aceita "POST" para impedir que um site externo ou uma imagem maliciosa force o logout do utilizador através de um simples link GET
from django.contrib.auth import views as auth_views

app_name = 'savemore'

urlpatterns = [
    path('', views.MovementListView.as_view(), name='home'),
    path('movement/create/', views.MovementCreateView.as_view(), name='movement_create'),
    path('movement/<int:pk>/update/', views.MovementUpdateView.as_view(), name='movement_update'),
    path('login/', auth_views.LoginView.as_view(template_name='savemore/login.html', next_page='savemore:home', redirect_authenticated_user=True), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='savemore:login'), name='logout'),
    path('movement/<int:pk>/delete', views.MovementDeleteView.as_view(), name='movement_delete')
]