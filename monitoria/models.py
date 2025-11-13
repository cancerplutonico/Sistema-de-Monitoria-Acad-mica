from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone
from disciplina.models import Disciplina


class Monitoria(models.Model):
    """
    Modelo para representar uma sessão de monitoria.
    """
    disciplina = models.ForeignKey(
        Disciplina,
        on_delete=models.CASCADE,
        related_name='monitorias',
        verbose_name='Disciplina',
        help_text='Disciplina da monitoria'
    )
    monitor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='monitorias_ministradas',
        limit_choices_to={'is_monitor': True},
        verbose_name='Monitor',
        help_text='Monitor responsável pela sessão'
    )
    titulo = models.CharField(
        'Título',
        max_length=200,
        help_text='Título ou tema da monitoria'
    )
    descricao = models.TextField(
        'Descrição',
        blank=True,
        help_text='Descrição detalhada do conteúdo da monitoria'
    )
    data = models.DateField(
        'Data',
        help_text='Data da monitoria'
    )
    horario_inicio = models.TimeField(
        'Horário de Início',
        help_text='Horário de início da monitoria'
    )
    horario_fim = models.TimeField(
        'Horário de Término',
        help_text='Horário de término da monitoria'
    )
    local = models.CharField(
        'Local',
        max_length=200,
        blank=True,
        help_text='Local onde ocorrerá a monitoria (sala, laboratório, online, etc.)'
    )
    vagas = models.PositiveIntegerField(
        'Vagas Disponíveis',
        default=10,
        help_text='Número total de vagas disponíveis'
    )
    ativa = models.BooleanField(
        'Ativa',
        default=True,
        help_text='Indica se a monitoria está ativa e aceita inscrições'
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
        verbose_name = 'Monitoria'
        verbose_name_plural = 'Monitorias'
        ordering = ['data', 'horario_inicio']
    
    def __str__(self):
        return f"{self.titulo} - {self.disciplina.codigo} ({self.data})"
    
    def clean(self):
        """Validações customizadas"""
        super().clean()
        
        # Validar se horário de fim é posterior ao horário de início
        if self.horario_inicio and self.horario_fim:
            if self.horario_fim <= self.horario_inicio:
                raise ValidationError({
                    'horario_fim': 'O horário de término deve ser posterior ao horário de início.'
                })
        
        # Validar se a data não é no passado
        if self.data and self.data < timezone.now().date():
            raise ValidationError({
                'data': 'A data da monitoria não pode ser no passado.'
            })
    
    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
    
    def get_vagas_ocupadas(self):
        """Retorna o número de vagas ocupadas (inscrições confirmadas)"""
        return self.inscricoes.count()
    
    def get_vagas_disponiveis(self):
        """Retorna o número de vagas ainda disponíveis"""
        return self.vagas - self.get_vagas_ocupadas()
    
    def tem_vagas(self):
        """Verifica se ainda há vagas disponíveis"""
        return self.get_vagas_disponiveis() > 0
    
    def esta_aberta_para_inscricao(self):
        """Verifica se a monitoria está aberta para inscrições"""
        agora = timezone.now()
        data_monitoria = timezone.make_aware(
            timezone.datetime.combine(self.data, self.horario_inicio)
        )
        return self.ativa and self.tem_vagas() and data_monitoria > agora


class Inscricao(models.Model):
    """
    Modelo para representar a inscrição de um aluno em uma monitoria.
    """
    monitoria = models.ForeignKey(
        Monitoria,
        on_delete=models.CASCADE,
        related_name='inscricoes',
        verbose_name='Monitoria',
        help_text='Monitoria na qual o aluno está inscrito'
    )
    aluno = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='inscricoes_monitoria',
        limit_choices_to={'is_aluno': True},
        verbose_name='Aluno',
        help_text='Aluno inscrito na monitoria'
    )
    data_inscricao = models.DateTimeField(
        'Data de Inscrição',
        auto_now_add=True,
        help_text='Data e hora em que a inscrição foi realizada'
    )
    presente = models.BooleanField(
        'Presente',
        default=False,
        help_text='Indica se o aluno compareceu à monitoria'
    )
    observacoes = models.TextField(
        'Observações',
        blank=True,
        help_text='Observações sobre a inscrição ou participação'
    )
    
    class Meta:
        verbose_name = 'Inscrição'
        verbose_name_plural = 'Inscrições'
        ordering = ['data_inscricao']
        unique_together = ['monitoria', 'aluno']  # Um aluno não pode se inscrever duas vezes na mesma monitoria
    
    def __str__(self):
        return f"{self.aluno.get_full_name() or self.aluno.username} - {self.monitoria.titulo}"
    
    def clean(self):
        """Validações customizadas"""
        super().clean()
        
        # Validar se ainda há vagas disponíveis
        if self.monitoria and not self.monitoria.tem_vagas():
            raise ValidationError('Não há mais vagas disponíveis para esta monitoria.')
        
        # Validar se a monitoria está ativa
        if self.monitoria and not self.monitoria.ativa:
            raise ValidationError('Esta monitoria não está mais aceitando inscrições.')
        
        # Validar se o aluno já está inscrito (apenas em criação)
        if not self.pk and self.monitoria and self.aluno:
            if Inscricao.objects.filter(monitoria=self.monitoria, aluno=self.aluno).exists():
                raise ValidationError('Você já está inscrito nesta monitoria.')
    
    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)


class Avaliacao(models.Model):
    """Avaliações de monitores por alunos."""
    monitoria = models.ForeignKey(Monitoria, on_delete=models.CASCADE, related_name='avaliacoes')
    aluno = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='avaliacoes_feitas')
    monitor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='avaliacoes_recebidas')
    nota = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comentario = models.TextField(blank=True)
    criada_em = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['monitoria', 'aluno']
        ordering = ['-criada_em']
        verbose_name = 'Avaliação'
        verbose_name_plural = 'Avaliações'
    
    def __str__(self):
        return f"{self.aluno.get_full_name()} - {self.nota}⭐"
