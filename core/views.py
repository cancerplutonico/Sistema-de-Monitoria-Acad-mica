from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.utils import timezone
from monitoria.models import Monitoria, Inscricao
from disciplina.models import Disciplina
from chat.models import Conversa, Mensagem


def home(request):
    """
    Landing page inicial do sistema.
    """
    return render(request, 'home.html')


@login_required
def dashboard(request):
    """
    Dashboard personalizado com estatísticas baseado no tipo de usuário.
    """
    user = request.user
    context = {'user': user}
    
    # Estatísticas para Alunos
    if user.is_aluno:
        inscricoes = Inscricao.objects.filter(aluno=user)
        context['total_inscricoes'] = inscricoes.count()
        context['inscricoes_presentes'] = inscricoes.filter(presente=True).count()
        context['proximas_monitorias'] = inscricoes.filter(
            monitoria__data__gte=timezone.now().date()
        ).select_related('monitoria__disciplina', 'monitoria__monitor').order_by('monitoria__data')[:5]
        context['conversas_ativas'] = Conversa.objects.filter(aluno=user).count()
    
    # Estatísticas para Monitores
    if user.is_monitor:
        monitorias = Monitoria.objects.filter(monitor=user)
        context['total_monitorias'] = monitorias.count()
        context['monitorias_futuras'] = monitorias.filter(data__gte=timezone.now().date()).count()
        context['total_alunos_atendidos'] = Inscricao.objects.filter(monitoria__monitor=user).values('aluno').distinct().count()
        context['presencas_total'] = Inscricao.objects.filter(monitoria__monitor=user, presente=True).count()
        context['proximas_monitorias_monitor'] = monitorias.filter(
            data__gte=timezone.now().date()
        ).order_by('data', 'horario_inicio')[:5]
        context['conversas_alunos'] = Conversa.objects.filter(monitor=user).count()
    
    # Estatísticas para Professores
    if user.is_professor:
        disciplinas = Disciplina.objects.filter(professor_responsavel=user)
        context['total_disciplinas'] = disciplinas.count()
        context['total_monitorias_disciplinas'] = Monitoria.objects.filter(disciplina__in=disciplinas).count()
        context['total_alunos_inscritos'] = Inscricao.objects.filter(
            monitoria__disciplina__in=disciplinas
        ).values('aluno').distinct().count()
        context['monitorias_por_disciplina'] = disciplinas.annotate(
            num_monitorias=Count('monitorias')
        ).order_by('-num_monitorias')[:5]
    
    # Estatísticas gerais
    context['total_mensagens'] = Mensagem.objects.filter(
        Q(remetente=user) | Q(conversa__aluno=user) | Q(conversa__monitor=user)
    ).count()
    
    return render(request, 'dashboard.html', context)
