from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Conversa, Mensagem
from users.models import Usuario


@login_required
def chat_lista(request):
    """
    Lista todas as conversas do usuário logado.
    """
    # Priorizar monitores/professores sobre alunos
    if request.user.is_monitor or request.user.is_professor or request.user.is_staff:
        conversas = Conversa.objects.filter(monitor=request.user).select_related('aluno')
    elif request.user.is_aluno:
        conversas = Conversa.objects.filter(aluno=request.user).select_related('monitor')
    else:
        messages.error(request, 'Apenas alunos, monitores e professores podem acessar o chat.')
        return redirect('monitoria_lista')
    
    # Adicionar contagem de mensagens não lidas para cada conversa
    for conversa in conversas:
        conversa.nao_lidas = conversa.mensagens_nao_lidas(request.user)
    
    return render(request, 'chat/lista.html', {'conversas': conversas})


@login_required
def chat_conversa(request, conversa_id):
    """
    Exibe uma conversa específica e suas mensagens.
    """
    conversa = get_object_or_404(Conversa, id=conversa_id)
    
    # Verificar se o usuário tem permissão para acessar a conversa
    if request.user != conversa.aluno and request.user != conversa.monitor:
        messages.error(request, 'Você não tem permissão para acessar esta conversa.')
        return redirect('chat_lista')
    
    # Marcar mensagens como lidas
    mensagens_nao_lidas = conversa.mensagens.filter(lida=False).exclude(remetente=request.user)
    for mensagem in mensagens_nao_lidas:
        mensagem.marcar_como_lida()
    
    # Processar envio de nova mensagem
    if request.method == 'POST':
        conteudo = request.POST.get('conteudo', '').strip()
        if conteudo:
            Mensagem.objects.create(
                conversa=conversa,
                remetente=request.user,
                conteudo=conteudo
            )
            messages.success(request, 'Mensagem enviada!')
            return redirect('chat_conversa', conversa_id=conversa.id)
        else:
            messages.error(request, 'A mensagem não pode estar vazia.')
    
    mensagens = conversa.mensagens.all()
    
    # Determinar o outro participante
    outro_usuario = conversa.monitor if request.user == conversa.aluno else conversa.aluno
    
    return render(request, 'chat/conversa.html', {
        'conversa': conversa,
        'mensagens': mensagens,
        'outro_usuario': outro_usuario
    })


@login_required
def chat_nova_conversa(request):
    """
    Permite aluno iniciar conversa com um monitor.
    Monitores não podem iniciar conversas, apenas receber.
    """
    # Apenas alunos puros (não monitores) podem iniciar conversas
    if not request.user.is_aluno or request.user.is_monitor:
        messages.error(request, 'Apenas alunos podem iniciar conversas. Monitores recebem conversas dos alunos.')
        return redirect('chat_lista')
    
    if request.method == 'POST':
        monitor_id = request.POST.get('monitor_id')
        monitor = get_object_or_404(Usuario, id=monitor_id)
        
        # Verificar se é monitor ou professor
        if not (monitor.is_monitor or monitor.is_professor):
            messages.error(request, 'Você só pode iniciar conversas com monitores ou professores.')
            return redirect('chat_nova_conversa')
        
        # Verificar se já existe conversa
        conversa, created = Conversa.objects.get_or_create(
            aluno=request.user,
            monitor=monitor
        )
        
        if created:
            messages.success(request, f'Conversa iniciada com {monitor.get_full_name()}!')
        
        return redirect('chat_conversa', conversa_id=conversa.id)
    
    # Listar monitores e professores disponíveis
    monitores = Usuario.objects.filter(Q(is_monitor=True) | Q(is_professor=True)).distinct()
    
    return render(request, 'chat/nova_conversa.html', {'monitores': monitores})
