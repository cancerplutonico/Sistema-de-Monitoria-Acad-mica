from django.db import models
from django.conf import settings
from django.utils import timezone


class Conversa(models.Model):
    """
    Representa uma conversa entre um aluno e um monitor/professor.
    """
    aluno = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='conversas_como_aluno',
        limit_choices_to={'is_aluno': True}
    )
    monitor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='conversas_como_monitor'
    )
    criada_em = models.DateTimeField(auto_now_add=True)
    atualizada_em = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Conversa'
        verbose_name_plural = 'Conversas'
        ordering = ['-atualizada_em']
        unique_together = ['aluno', 'monitor']
    
    def __str__(self):
        return f"Conversa entre {self.aluno.get_full_name()} e {self.monitor.get_full_name()}"
    
    def ultima_mensagem(self):
        """Retorna a última mensagem da conversa"""
        return self.mensagens.order_by('-enviada_em').first()
    
    def mensagens_nao_lidas(self, usuario):
        """Retorna quantidade de mensagens não lidas para o usuário"""
        return self.mensagens.filter(lida=False).exclude(remetente=usuario).count()


class Mensagem(models.Model):
    """
    Representa uma mensagem dentro de uma conversa.
    """
    conversa = models.ForeignKey(
        Conversa,
        on_delete=models.CASCADE,
        related_name='mensagens'
    )
    remetente = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='mensagens_enviadas'
    )
    conteudo = models.TextField(verbose_name='Mensagem')
    enviada_em = models.DateTimeField(default=timezone.now)
    lida = models.BooleanField(default=False)
    
    class Meta:
        verbose_name = 'Mensagem'
        verbose_name_plural = 'Mensagens'
        ordering = ['enviada_em']
    
    def __str__(self):
        return f"{self.remetente.username}: {self.conteudo[:50]}"
    
    def marcar_como_lida(self):
        """Marca a mensagem como lida"""
        if not self.lida:
            self.lida = True
            self.save(update_fields=['lida'])
