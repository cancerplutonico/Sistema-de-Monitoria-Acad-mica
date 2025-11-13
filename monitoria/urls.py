from django.urls import path
from . import views

urlpatterns = [
    # Listagem pública de monitorias
    path('', views.monitoria_lista, name='monitoria_lista'),
    path('monitoria/<int:pk>/', views.monitoria_detalhe, name='monitoria_detalhe'),
    
    # Gerenciamento de monitorias (Monitor/Professor/Admin)
    path('minhas-monitorias/', views.monitoria_minhas, name='monitoria_minhas'),
    path('monitoria/criar/', views.monitoria_criar, name='monitoria_criar'),
    path('monitoria/<int:pk>/editar/', views.monitoria_editar, name='monitoria_editar'),
    path('monitoria/<int:pk>/deletar/', views.monitoria_deletar, name='monitoria_deletar'),
    
    # Inscrições
    path('monitoria/<int:pk>/inscrever/', views.inscricao_criar, name='inscricao_criar'),
    path('minhas-inscricoes/', views.inscricao_minhas, name='inscricao_minhas'),
    path('inscricao/<int:pk>/cancelar/', views.inscricao_cancelar, name='inscricao_cancelar'),
    
    # Presença
    path('monitoria/<int:pk>/presenca/', views.monitoria_presenca, name='monitoria_presenca'),
    path('monitoria/<int:pk>/avaliar/', views.avaliar_monitoria, name='avaliar_monitoria'),
]
