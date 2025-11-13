from django.db import models
from django.conf import settings


class Disciplina(models.Model):
    """
    Modelo para representar uma disciplina acadêmica.
    """
    nome = models.CharField(
        'Nome da Disciplina',
        max_length=200,
        help_text='Nome completo da disciplina'
    )
    codigo = models.CharField(
        'Código',
        max_length=20,
        unique=True,
        help_text='Código único da disciplina (ex: MAT101)'
    )
    professor_responsavel = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='disciplinas_responsavel',
        limit_choices_to={'is_professor': True},
        verbose_name='Professor Responsável',
        help_text='Professor responsável pela disciplina'
    )
    descricao = models.TextField(
        'Descrição',
        blank=True,
        help_text='Descrição da disciplina (opcional)'
    )
    carga_horaria = models.PositiveIntegerField(
        'Carga Horária',
        null=True,
        blank=True,
        help_text='Carga horária total em horas'
    )
    ativa = models.BooleanField(
        'Ativa',
        default=True,
        help_text='Indica se a disciplina está ativa'
    )
    criada_em = models.DateTimeField(
        'Criada em',
        auto_now_add=True
    )
    atualizada_em = models.DateTimeField(
        'Atualizada em',
        auto_now=True
    )
    
    class Meta:
        verbose_name = 'Disciplina'
        verbose_name_plural = 'Disciplinas'
        ordering = ['nome']
    
    def __str__(self):
        return f"{self.codigo} - {self.nome}"
    
    def get_total_monitorias(self):
        """Retorna o total de monitorias ativas da disciplina"""
        return self.monitorias.filter(ativa=True).count()
