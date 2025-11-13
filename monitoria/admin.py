from django.contrib import admin
from .models import Monitoria, Inscricao


class InscricaoInline(admin.TabularInline):
    """
    Inline para exibir inscrições dentro do admin de Monitoria.
    """
    model = Inscricao
    extra = 0
    readonly_fields = ['data_inscricao']
    fields = ['aluno', 'data_inscricao', 'presente', 'observacoes']


@admin.register(Monitoria)
class MonitoriaAdmin(admin.ModelAdmin):
    """
    Configuração do painel administrativo para o modelo Monitoria.
    """
    list_display = [
        'titulo', 'disciplina', 'monitor', 'data', 
        'horario_inicio', 'horario_fim', 'get_vagas_info', 'ativa'
    ]
    list_filter = ['ativa', 'disciplina', 'monitor', 'data']
    search_fields = ['titulo', 'descricao', 'disciplina__nome', 'disciplina__codigo']
    readonly_fields = ['criada_em', 'atualizada_em', 'get_vagas_ocupadas', 'get_vagas_disponiveis']
    inlines = [InscricaoInline]
    date_hierarchy = 'data'
    
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('titulo', 'disciplina', 'monitor', 'descricao')
        }),
        ('Data e Horário', {
            'fields': ('data', 'horario_inicio', 'horario_fim', 'local')
        }),
        ('Vagas', {
            'fields': ('vagas', 'get_vagas_ocupadas', 'get_vagas_disponiveis')
        }),
        ('Status', {
            'fields': ('ativa',)
        }),
        ('Datas do Sistema', {
            'fields': ('criada_em', 'atualizada_em'),
            'classes': ('collapse',)
        }),
    )
    
    def get_vagas_info(self, obj):
        """Exibe informações sobre vagas na listagem"""
        ocupadas = obj.get_vagas_ocupadas()
        total = obj.vagas
        disponiveis = obj.get_vagas_disponiveis()
        return f"{ocupadas}/{total} ({disponiveis} disponíveis)"
    get_vagas_info.short_description = 'Vagas'


@admin.register(Inscricao)
class InscricaoAdmin(admin.ModelAdmin):
    """
    Configuração do painel administrativo para o modelo Inscricao.
    """
    list_display = ['aluno', 'monitoria', 'data_inscricao', 'presente']
    list_filter = ['presente', 'data_inscricao', 'monitoria__disciplina']
    search_fields = [
        'aluno__username', 'aluno__first_name', 'aluno__last_name',
        'monitoria__titulo', 'monitoria__disciplina__nome'
    ]
    readonly_fields = ['data_inscricao']
    
    fieldsets = (
        ('Inscrição', {
            'fields': ('monitoria', 'aluno', 'data_inscricao')
        }),
        ('Status', {
            'fields': ('presente', 'observacoes')
        }),
    )
