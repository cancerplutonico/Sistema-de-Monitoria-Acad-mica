from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.exceptions import PermissionDenied
from .models import Disciplina
from django import forms


class DisciplinaForm(forms.ModelForm):
    """
    Formulário para criar e editar disciplinas.
    """
    class Meta:
        model = Disciplina
        fields = ['nome', 'codigo', 'professor_responsavel', 'descricao', 'carga_horaria', 'ativa']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control'}),
            'codigo': forms.TextInput(attrs={'class': 'form-control'}),
            'professor_responsavel': forms.Select(attrs={'class': 'form-control'}),
            'descricao': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'carga_horaria': forms.NumberInput(attrs={'class': 'form-control'}),
            'ativa': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Filtrar apenas professores
        from users.models import Usuario
        self.fields['professor_responsavel'].queryset = Usuario.objects.filter(is_professor=True)


def verificar_permissao_disciplina(user):
    """Verifica se o usuário tem permissão para gerenciar disciplinas"""
    if not (user.is_staff or user.is_professor):
        raise PermissionDenied("Você não tem permissão para acessar esta página.")


@login_required
def disciplina_lista(request):
    """
    Listagem de disciplinas (apenas Admin/Professor).
    """
    try:
        verificar_permissao_disciplina(request.user)
    except PermissionDenied as e:
        messages.error(request, str(e))
        return redirect('monitoria_lista')
    
    disciplinas = Disciplina.objects.filter(ativa=True).select_related('professor_responsavel')
    return render(request, 'disciplina/lista.html', {'disciplinas': disciplinas})


@login_required
def disciplina_criar(request):
    """
    Criar nova disciplina.
    """
    try:
        verificar_permissao_disciplina(request.user)
    except PermissionDenied as e:
        messages.error(request, str(e))
        return redirect('monitoria_lista')
    
    if request.method == 'POST':
        form = DisciplinaForm(request.POST)
        if form.is_valid():
            disciplina = form.save()
            messages.success(request, f'Disciplina "{disciplina.nome}" criada com sucesso!')
            return redirect('disciplina_lista')
    else:
        form = DisciplinaForm()
    
    return render(request, 'disciplina/form.html', {
        'form': form,
        'titulo': 'Nova Disciplina',
        'botao': 'Criar'
    })


@login_required
def disciplina_detalhe(request, pk):
    """
    Detalhes de uma disciplina.
    """
    try:
        verificar_permissao_disciplina(request.user)
    except PermissionDenied as e:
        messages.error(request, str(e))
        return redirect('monitoria_lista')
    
    disciplina = get_object_or_404(Disciplina, pk=pk)
    monitorias = disciplina.monitorias.all()
    
    return render(request, 'disciplina/detalhe.html', {
        'disciplina': disciplina,
        'monitorias': monitorias
    })


@login_required
def disciplina_editar(request, pk):
    """
    Editar disciplina existente.
    """
    try:
        verificar_permissao_disciplina(request.user)
    except PermissionDenied as e:
        messages.error(request, str(e))
        return redirect('monitoria_lista')
    
    disciplina = get_object_or_404(Disciplina, pk=pk)
    
    if request.method == 'POST':
        form = DisciplinaForm(request.POST, instance=disciplina)
        if form.is_valid():
            form.save()
            messages.success(request, f'Disciplina "{disciplina.nome}" atualizada com sucesso!')
            return redirect('disciplina_lista')
    else:
        form = DisciplinaForm(instance=disciplina)
    
    return render(request, 'disciplina/form.html', {
        'form': form,
        'titulo': 'Editar Disciplina',
        'botao': 'Salvar',
        'disciplina': disciplina
    })


@login_required
def disciplina_deletar(request, pk):
    """
    Deletar disciplina.
    """
    try:
        verificar_permissao_disciplina(request.user)
    except PermissionDenied as e:
        messages.error(request, str(e))
        return redirect('monitoria_lista')
    
    disciplina = get_object_or_404(Disciplina, pk=pk)
    
    if request.method == 'POST':
        nome = disciplina.nome
        disciplina.delete()
        messages.success(request, f'Disciplina "{nome}" excluída com sucesso!')
        return redirect('disciplina_lista')
    
    return render(request, 'disciplina/confirmar_exclusao.html', {'disciplina': disciplina})
