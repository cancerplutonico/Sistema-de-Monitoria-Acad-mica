from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario


@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    """
    Configuração do painel administrativo para o modelo Usuario.
    """
    # Campos exibidos na listagem
    list_display = ['username', 'email', 'first_name', 'last_name', 'get_perfil', 'is_active']
    list_filter = ['is_professor', 'is_aluno', 'is_monitor', 'is_staff', 'is_active']
    search_fields = ['username', 'email', 'first_name', 'last_name']
    
    # Organização dos campos no formulário de edição
    fieldsets = UserAdmin.fieldsets + (
        ('Perfis de Acesso', {
            'fields': ('is_professor', 'is_aluno', 'is_monitor')
        }),
    )
    
    # Campos no formulário de criação
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Perfis de Acesso', {
            'fields': ('is_professor', 'is_aluno', 'is_monitor')
        }),
    )
