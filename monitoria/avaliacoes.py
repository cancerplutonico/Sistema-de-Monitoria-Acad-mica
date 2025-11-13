from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator


class Avaliacao(models.Model):
    """
    Modelo para avaliações de monitores por alunos.
    """
    monitoria = models.ForeignKey(
        'monitoria.Monitoria',
        on_delete=models.CASCADE,
        related_name='avaliacoes'
    )
    aluno = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='avaliacoes_feitas'
    )
    monitor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='avaliacoes_recebidas'
    )
    nota = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text='Nota de 1 a 5 estrelas'
    )
    comentario = models.TextField(blank=True)
    criada_em = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['monitoria', 'aluno']
        ordering = ['-criada_em']
    
    def __str__(self):
        return f"{self.aluno.get_full_name()} avaliou {self.monitor.get_full_name()} - {self.nota}⭐"
