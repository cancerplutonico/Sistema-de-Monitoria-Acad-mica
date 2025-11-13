from django.urls import path
from . import views

urlpatterns = [
    path('', views.disciplina_lista, name='disciplina_lista'),
    path('criar/', views.disciplina_criar, name='disciplina_criar'),
    path('<int:pk>/', views.disciplina_detalhe, name='disciplina_detalhe'),
    path('<int:pk>/editar/', views.disciplina_editar, name='disciplina_editar'),
    path('<int:pk>/deletar/', views.disciplina_deletar, name='disciplina_deletar'),
]
