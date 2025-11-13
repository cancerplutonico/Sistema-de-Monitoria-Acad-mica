from django.contrib import admin
from .models import Disciplina


@admin.register(Disciplina)
class DisciplinaAdmin(admin.ModelAdmin):
    """
    Configuração do painel administrativo para o modelo Disciplina.
    """
    list_display = ['codigo', 'nome', 'professor_responsavel', 'carga_horaria', 'ativa', 'criada_em']
    list_filter = ['ativa', 'professor_responsavel', 'criada_em']
    search_fields = ['nome', 'codigo', 'descricao']
    readonly_fields = ['criada_em', 'atualizada_em']
    
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('nome', 'codigo', 'professor_responsavel')
        }),
        ('Detalhes', {
            'fields': ('descricao', 'carga_horaria', 'ativa')
        }),
        ('Datas', {
            'fields': ('criada_em', 'atualizada_em'),
            'classes': ('collapse',)
        }),
    )
