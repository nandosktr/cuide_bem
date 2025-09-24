#from django.urls import path
#from .views import DashboardView, IdosoDetailView, NovaAnotacaoView

#urlpatterns = [
#    path('', DashboardView.as_view(), name='dashboard'),
#    path('idoso/<int:pk>/', IdosoDetailView.as_view(), name='idoso_detail'),
#    path('idoso/<int:pk>/nova-anotacao/', NovaAnotacaoView.as_view(), name='nova_anotacao'),


from django.urls import path
from .views import HomeView, DashboardView, IdosoDetailView, EditarAnotacaoView, DeletarAnotacaoView, NovaAnotacaoView, CadastroIdosoView


urlpatterns = [
    path('', HomeView.as_view(), name='home'),  
    path('home/', HomeView.as_view(), name='home_alt'),# Página inicial
    path('lista_idoso/', DashboardView.as_view(), name='lista'),  # Alias "/lista"
    path('idoso/<int:pk>/', IdosoDetailView.as_view(), name='idoso_detail'),
    path('idoso/<int:pk>/nova-anotacao/', NovaAnotacaoView.as_view(), name='nova_anotacao'),
    path('anotacao/<int:pk>/editar/', EditarAnotacaoView.as_view(), name='editar_anotacao'),
    path('anotacao/<int:pk>/deletar/', DeletarAnotacaoView.as_view(), name='deletar_anotacao'),
    path('cadastro/', CadastroIdosoView.as_view(), name='cadastro_idoso'),
]