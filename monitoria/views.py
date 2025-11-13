from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.exceptions import PermissionDenied, ValidationError
from django.core.paginator import Paginator
from django.db.models import Q, Avg
from .models import Monitoria, Inscricao, Avaliacao
from disciplina.models import Disciplina
from django import forms


class MonitoriaForm(forms.ModelForm):
    """
    Formulário para criar e editar monitorias.
    """
    class Meta:
        model = Monitoria
        fields = ['disciplina', 'monitor', 'titulo', 'descricao', 'data', 
                  'horario_inicio', 'horario_fim', 'local', 'vagas', 'ativa']
        widgets = {
            'disciplina': forms.Select(attrs={'class': 'form-control'}),
            'monitor': forms.Select(attrs={'class': 'form-control'}),
            'titulo': forms.TextInput(attrs={'class': 'form-control'}),
            'descricao': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'data': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'horario_inicio': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'horario_fim': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'local': forms.TextInput(attrs={'class': 'form-control'}),
            'vagas': forms.NumberInput(attrs={'class': 'form-control'}),
            'ativa': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Filtrar apenas monitores
        from users.models import Usuario
        self.fields['monitor'].queryset = Usuario.objects.filter(is_monitor=True)
        self.fields['disciplina'].queryset = Disciplina.objects.filter(ativa=True)


def verificar_permissao_monitoria(user):
    """Verifica se o usuário tem permissão para gerenciar monitorias"""
    if not (user.is_staff or user.is_professor or user.is_monitor):
        raise PermissionDenied("Você não tem permissão para acessar esta página.")


def monitoria_lista(request):
    """
    Listagem pública de todas as monitorias disponíveis com busca e filtros.
    """
    monitorias = Monitoria.objects.filter(ativa=True).select_related('disciplina', 'monitor')
    
    # Filtros
    busca = request.GET.get('busca', '')
    disciplina_id = request.GET.get('disciplina', '')
    monitor_id = request.GET.get('monitor', '')
    data = request.GET.get('data', '')
    
    if busca:
        monitorias = monitorias.filter(
            Q(titulo__icontains=busca) | 
            Q(descricao__icontains=busca) |
            Q(disciplina__nome__icontains=busca) |
            Q(disciplina__codigo__icontains=busca)
        )
    
    if disciplina_id:
        monitorias = monitorias.filter(disciplina_id=disciplina_id)
    
    if monitor_id:
        monitorias = monitorias.filter(monitor_id=monitor_id)
    
    if data:
        monitorias = monitorias.filter(data=data)
    
    monitorias = monitorias.order_by('data', 'horario_inicio')
    
    # Paginação
    paginator = Paginator(monitorias, 10)  # 10 por página
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Dados para filtros
    disciplinas = Disciplina.objects.filter(ativa=True).order_by('nome')
    from users.models import Usuario
    monitores = Usuario.objects.filter(is_monitor=True).order_by('first_name', 'last_name')
    
    return render(request, 'monitoria/lista.html', {
        'page_obj': page_obj,
        'disciplinas': disciplinas,
        'monitores': monitores,
        'busca': busca,
        'disciplina_id': disciplina_id,
        'monitor_id': monitor_id,
        'data': data,
    })


def monitoria_detalhe(request, pk):
    """
    Detalhes de uma monitoria específica.
    """
    monitoria = get_object_or_404(Monitoria, pk=pk)
    
    # Verificar se o usuário já está inscrito
    ja_inscrito = False
    if request.user.is_authenticated and request.user.is_aluno:
        ja_inscrito = Inscricao.objects.filter(monitoria=monitoria, aluno=request.user).exists()
    
    return render(request, 'monitoria/detalhe.html', {
        'monitoria': monitoria,
        'ja_inscrito': ja_inscrito
    })


@login_required
def monitoria_minhas(request):
    """
    Lista as monitorias relacionadas ao usuário logado:
    - Monitores: suas próprias monitorias
    - Professores: monitorias das disciplinas que lecionam
    - Admin: todas as monitorias
    """
    try:
        verificar_permissao_monitoria(request.user)
    except PermissionDenied as e:
        messages.error(request, str(e))
        return redirect('monitoria_lista')
    
    # Admin vê todas as monitorias
    if request.user.is_staff:
        monitorias = Monitoria.objects.all().select_related('disciplina', 'monitor').order_by('-data')
    # Professor vê monitorias das suas disciplinas
    elif request.user.is_professor:
        monitorias = Monitoria.objects.filter(
            disciplina__professor_responsavel=request.user
        ).select_related('disciplina', 'monitor').order_by('-data')
    # Monitor vê suas próprias monitorias
    else:
        monitorias = Monitoria.objects.filter(monitor=request.user).select_related('disciplina').order_by('-data')
    
    return render(request, 'monitoria/minhas.html', {'monitorias': monitorias})


@login_required
def monitoria_criar(request):
    """
    Criar nova monitoria (Monitor/Professor/Admin).
    """
    try:
        verificar_permissao_monitoria(request.user)
    except PermissionDenied as e:
        messages.error(request, str(e))
        return redirect('monitoria_lista')
    
    if request.method == 'POST':
        form = MonitoriaForm(request.POST)
        if form.is_valid():
            try:
                monitoria = form.save()
                messages.success(request, f'Monitoria "{monitoria.titulo}" criada com sucesso!')
                return redirect('monitoria_minhas')
            except ValidationError as e:
                messages.error(request, str(e))
    else:
        # Preencher automaticamente o monitor com o usuário logado se for monitor
        initial = {}
        if request.user.is_monitor:
            initial['monitor'] = request.user
        form = MonitoriaForm(initial=initial)
    
    return render(request, 'monitoria/form.html', {
        'form': form,
        'titulo': 'Nova Monitoria',
        'botao': 'Criar'
    })


@login_required
def monitoria_editar(request, pk):
    """
    Editar monitoria existente.
    """
    try:
        verificar_permissao_monitoria(request.user)
    except PermissionDenied as e:
        messages.error(request, str(e))
        return redirect('monitoria_lista')
    
    monitoria = get_object_or_404(Monitoria, pk=pk)
    
    # Verificar se o usuário é o monitor da monitoria ou é admin/professor
    if not (request.user.is_staff or request.user.is_professor or monitoria.monitor == request.user):
        messages.error(request, 'Você não tem permissão para editar esta monitoria.')
        return redirect('monitoria_lista')
    
    if request.method == 'POST':
        form = MonitoriaForm(request.POST, instance=monitoria)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, f'Monitoria "{monitoria.titulo}" atualizada com sucesso!')
                return redirect('monitoria_minhas')
            except ValidationError as e:
                messages.error(request, str(e))
    else:
        form = MonitoriaForm(instance=monitoria)
    
    return render(request, 'monitoria/form.html', {
        'form': form,
        'titulo': 'Editar Monitoria',
        'botao': 'Salvar',
        'monitoria': monitoria
    })


@login_required
def monitoria_deletar(request, pk):
    """
    Deletar monitoria.
    """
    try:
        verificar_permissao_monitoria(request.user)
    except PermissionDenied as e:
        messages.error(request, str(e))
        return redirect('monitoria_lista')
    
    monitoria = get_object_or_404(Monitoria, pk=pk)
    
    # Verificar se o usuário é o monitor da monitoria ou é admin/professor
    if not (request.user.is_staff or request.user.is_professor or monitoria.monitor == request.user):
        messages.error(request, 'Você não tem permissão para excluir esta monitoria.')
        return redirect('monitoria_lista')
    
    if request.method == 'POST':
        titulo = monitoria.titulo
        monitoria.delete()
        messages.success(request, f'Monitoria "{titulo}" excluída com sucesso!')
        return redirect('monitoria_minhas')
    
    return render(request, 'monitoria/confirmar_exclusao.html', {'monitoria': monitoria})


@login_required
def inscricao_criar(request, pk):
    """
    Inscrever-se em uma monitoria.
    """
    if not request.user.is_aluno:
        messages.error(request, 'Apenas alunos podem se inscrever em monitorias.')
        return redirect('monitoria_lista')
    
    monitoria = get_object_or_404(Monitoria, pk=pk)
    
    # Verificar se já está inscrito
    if Inscricao.objects.filter(monitoria=monitoria, aluno=request.user).exists():
        messages.warning(request, 'Você já está inscrito nesta monitoria.')
        return redirect('monitoria_detalhe', pk=pk)
    
    # Verificar se a monitoria está aberta para inscrições
    if not monitoria.esta_aberta_para_inscricao():
        messages.error(request, 'Esta monitoria não está mais aceitando inscrições.')
        return redirect('monitoria_detalhe', pk=pk)
    
    try:
        inscricao = Inscricao.objects.create(
            monitoria=monitoria,
            aluno=request.user
        )
        messages.success(request, f'Inscrição realizada com sucesso na monitoria "{monitoria.titulo}"!')
        return redirect('inscricao_minhas')
    except ValidationError as e:
        messages.error(request, str(e))
        return redirect('monitoria_detalhe', pk=pk)


@login_required
def inscricao_minhas(request):
    """
    Listar inscrições do aluno logado.
    """
    if not request.user.is_aluno:
        messages.error(request, 'Apenas alunos podem acessar esta página.')
        return redirect('monitoria_lista')
    
    inscricoes = Inscricao.objects.filter(aluno=request.user).select_related(
        'monitoria__disciplina', 'monitoria__monitor'
    ).order_by('-data_inscricao')
    return render(request, 'monitoria/minhas_inscricoes.html', {'inscricoes': inscricoes})


@login_required
def inscricao_cancelar(request, pk):
    """
    Cancelar inscrição em monitoria.
    """
    inscricao = get_object_or_404(Inscricao, pk=pk)
    
    # Verificar se o usuário é o dono da inscrição
    if inscricao.aluno != request.user:
        messages.error(request, 'Você não tem permissão para cancelar esta inscrição.')
        return redirect('inscricao_minhas')
    
    if request.method == 'POST':
        monitoria_titulo = inscricao.monitoria.titulo
        inscricao.delete()
        messages.success(request, f'Inscrição na monitoria "{monitoria_titulo}" cancelada com sucesso!')
        return redirect('inscricao_minhas')
    
    return render(request, 'monitoria/confirmar_cancelamento.html', {'inscricao': inscricao})


@login_required
def monitoria_presenca(request, pk):
    """
    Visualizar e marcar presença dos alunos inscritos na monitoria.
    Apenas monitores e professores podem acessar.
    """
    monitoria = get_object_or_404(Monitoria, pk=pk)
    
    # Verificar permissão
    if not (request.user.is_staff or request.user.is_professor or 
            (request.user.is_monitor and monitoria.monitor == request.user)):
        messages.error(request, 'Você não tem permissão para acessar esta página.')
        return redirect('monitoria_lista')
    
    inscricoes = monitoria.inscricoes.select_related('aluno').order_by('aluno__first_name', 'aluno__last_name')
    
    if request.method == 'POST':
        # Marcar/desmarcar presença
        inscricao_id = request.POST.get('inscricao_id')
        inscricao = get_object_or_404(Inscricao, id=inscricao_id, monitoria=monitoria)
        inscricao.presente = not inscricao.presente
        inscricao.save()
        
        status = "presente" if inscricao.presente else "ausente"
        messages.success(request, f'{inscricao.aluno.get_full_name()} marcado como {status}!')
        return redirect('monitoria_presenca', pk=pk)
    
    presentes_count = inscricoes.filter(presente=True).count()
    total_count = inscricoes.count()
    
    return render(request, 'monitoria/presenca.html', {
        'monitoria': monitoria,
        'inscricoes': inscricoes,
        'presentes_count': presentes_count,
        'total_count': total_count,
    })


@login_required
def avaliar_monitoria(request, pk):
    """Avaliar uma monitoria após participação."""
    monitoria = get_object_or_404(Monitoria, pk=pk)
    inscricao = get_object_or_404(Inscricao, monitoria=monitoria, aluno=request.user)
    
    if not inscricao.presente:
        messages.error(request, 'Você só pode avaliar monitorias que compareceu.')
        return redirect('inscricao_minhas')
    
    if Avaliacao.objects.filter(monitoria=monitoria, aluno=request.user).exists():
        messages.warning(request, 'Você já avaliou esta monitoria.')
        return redirect('inscricao_minhas')
    
    if request.method == 'POST':
        nota = int(request.POST.get('nota', 0))
        comentario = request.POST.get('comentario', '')
        if 1 <= nota <= 5:
            Avaliacao.objects.create(
                monitoria=monitoria, aluno=request.user, 
                monitor=monitoria.monitor, nota=nota, comentario=comentario
            )
            messages.success(request, 'Avaliação enviada com sucesso!')
            return redirect('inscricao_minhas')
    
    return render(request, 'monitoria/avaliar.html', {'monitoria': monitoria})

