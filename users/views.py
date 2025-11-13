from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django import forms
from .models import Usuario


class RegistroForm(UserCreationForm):
    """
    Formulário customizado para registro de usuários.
    """
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'class': 'form-control'})
    )
    first_name = forms.CharField(
        max_length=150,
        required=True,
        label='Nome',
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    last_name = forms.CharField(
        max_length=150,
        required=True,
        label='Sobrenome',
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    
    TIPO_USUARIO_CHOICES = [
        ('aluno', 'Aluno'),
        ('monitor', 'Monitor'),
        ('professor', 'Professor'),
    ]
    
    tipo_usuario = forms.ChoiceField(
        choices=TIPO_USUARIO_CHOICES,
        required=True,
        label='Tipo de Usuário',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input'}),
        initial='aluno'
    )
    
    class Meta:
        model = Usuario
        fields = ['username', 'email', 'first_name', 'last_name', 'tipo_usuario', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({'class': 'form-control'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control'})


def registro(request):
    """
    View para registro de novos usuários.
    Por padrão, novos usuários são criados como alunos.
    """
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            
            # Definir tipo de usuário baseado na escolha
            tipo_usuario = form.cleaned_data.get('tipo_usuario')
            if tipo_usuario == 'aluno':
                user.is_aluno = True
                user.is_monitor = False
                user.is_professor = False
            elif tipo_usuario == 'monitor':
                user.is_aluno = True  # Monitor também é aluno
                user.is_monitor = True
                user.is_professor = False
            elif tipo_usuario == 'professor':
                user.is_aluno = False
                user.is_monitor = False
                user.is_professor = True
            
            user.save()
            
            # Fazer login automaticamente após o registro
            login(request, user)
            
            tipo_labels = {
                'aluno': 'Aluno',
                'monitor': 'Monitor',
                'professor': 'Professor'
            }
            tipo_label = tipo_labels.get(tipo_usuario, 'Usuário')
            messages.success(request, f'Bem-vindo(a), {user.get_full_name()}! Sua conta foi criada com sucesso como {tipo_label}.')
            return redirect('home')
    else:
        form = RegistroForm()
    
    return render(request, 'registration/registro.html', {'form': form})


class PerfilForm(forms.ModelForm):
    """
    Formulário para editar perfil do usuário.
    """
    class Meta:
        model = Usuario
        fields = ['first_name', 'last_name', 'email', 'avatar', 'bio']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'avatar': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
            'bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Conte um pouco sobre você...'}),
        }
        labels = {
            'first_name': 'Nome',
            'last_name': 'Sobrenome',
            'email': 'E-mail',
            'avatar': 'Foto de Perfil',
            'bio': 'Biografia',
        }


@login_required
def perfil(request):
    """
    View para visualizar e editar perfil do usuário.
    """
    if request.method == 'POST':
        form = PerfilForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Perfil atualizado com sucesso!')
            return redirect('perfil')
    else:
        form = PerfilForm(instance=request.user)
    
    return render(request, 'users/perfil.html', {'form': form})

