from .models import Mensagem


def mensagens_nao_lidas(request):
    """
    Context processor que retorna o número de mensagens não lidas
    para o usuário logado.
    """
    if request.user.is_authenticated:
        # Contar mensagens não lidas onde o usuário NÃO é o remetente
        count = Mensagem.objects.filter(
            lida=False
        ).exclude(
            remetente=request.user
        ).filter(
            conversa__aluno=request.user
        ).count() if request.user.is_aluno else 0
        
        # Se for monitor/professor, contar mensagens nas conversas onde é monitor
        if request.user.is_monitor or request.user.is_professor or request.user.is_staff:
            count = Mensagem.objects.filter(
                lida=False,
                conversa__monitor=request.user
            ).exclude(
                remetente=request.user
            ).count()
        
        return {'mensagens_nao_lidas_total': count}
    
    return {'mensagens_nao_lidas_total': 0}
