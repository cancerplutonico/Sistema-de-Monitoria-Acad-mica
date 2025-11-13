from django.contrib import admin
from .models import Conversa, Mensagem


class MensagemInline(admin.TabularInline):
    model = Mensagem
    extra = 0
    readonly_fields = ['enviada_em', 'lida']
    fields = ['remetente', 'conteudo', 'enviada_em', 'lida']


@admin.register(Conversa)
class ConversaAdmin(admin.ModelAdmin):
    list_display = ['id', 'aluno', 'monitor', 'criada_em', 'atualizada_em']
    list_filter = ['criada_em', 'atualizada_em']
    search_fields = ['aluno__username', 'aluno__first_name', 'aluno__last_name',
                     'monitor__username', 'monitor__first_name', 'monitor__last_name']
    readonly_fields = ['criada_em', 'atualizada_em']
    inlines = [MensagemInline]


@admin.register(Mensagem)
class MensagemAdmin(admin.ModelAdmin):
    list_display = ['id', 'conversa', 'remetente', 'conteudo_resumido', 'enviada_em', 'lida']
    list_filter = ['lida', 'enviada_em']
    search_fields = ['conteudo', 'remetente__username']
    readonly_fields = ['enviada_em']
    
    def conteudo_resumido(self, obj):
        return obj.conteudo[:50] + '...' if len(obj.conteudo) > 50 else obj.conteudo
    conteudo_resumido.short_description = 'Conteúdo'
