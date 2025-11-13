from django.db import models
from django.contrib.auth.models import AbstractUser
from PIL import Image
import os


class Usuario(AbstractUser):
    """
    Modelo de usuário customizado para o Sistema de Monitoria Acadêmica.
    
    Perfis disponíveis:
    - Admin: is_staff=True (campo padrão do AbstractUser)
    - Professor: is_professor=True
    - Aluno: is_aluno=True (padrão)
    - Monitor: is_monitor=True (aluno que também é monitor)
    """
    is_professor = models.BooleanField(
        'Professor',
        default=False,
        help_text='Indica se o usuário é um professor'
    )
    is_aluno = models.BooleanField(
        'Aluno',
        default=True,
        help_text='Indica se o usuário é um aluno'
    )
    is_monitor = models.BooleanField(
        'Monitor',
        default=False,
        help_text='Indica se o usuário é um monitor (aluno que ministra monitoria)'
    )
    avatar = models.ImageField(
        'Avatar',
        upload_to='avatars/',
        blank=True,
        null=True,
        help_text='Foto de perfil do usuário'
    )
    bio = models.TextField(
        'Biografia',
        blank=True,
        help_text='Biografia ou descrição do usuário'
    )
    
    class Meta:
        verbose_name = 'Usuário'
        verbose_name_plural = 'Usuários'
    
    def __str__(self):
        return f"{self.get_full_name() or self.username}"
    
    def get_perfil(self):
        """Retorna o perfil principal do usuário"""
        if self.is_staff:
            return "Administrador"
        elif self.is_professor:
            return "Professor"
        elif self.is_monitor:
            return "Monitor"
        elif self.is_aluno:
            return "Aluno"
        return "Usuário"
    
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        
        # Redimensionar avatar se existir
        if self.avatar:
            img = Image.open(self.avatar.path)
            
            if img.height > 300 or img.width > 300:
                output_size = (300, 300)
                img.thumbnail(output_size)
                img.save(self.avatar.path)

