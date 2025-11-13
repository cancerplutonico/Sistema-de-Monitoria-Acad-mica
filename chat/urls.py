from django.urls import path
from . import views

urlpatterns = [
    path('', views.chat_lista, name='chat_lista'),
    path('conversa/<int:conversa_id>/', views.chat_conversa, name='chat_conversa'),
    path('nova/', views.chat_nova_conversa, name='chat_nova_conversa'),
]
