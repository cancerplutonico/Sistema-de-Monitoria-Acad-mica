from django.core.management.base import BaseCommand
from users.models import Usuario


class Command(BaseCommand):
    help = 'Cria usuários de teste para o sistema de monitoria'

    def handle(self, *args, **kwargs):
        # Criar superusuário (Admin)
        if not Usuario.objects.filter(username='admin').exists():
            Usuario.objects.create_superuser(
                username='admin',
                email='admin@monitoria.com',
                password='admin123',
                first_name='Administrador',
                last_name='Sistema'
            )
            self.stdout.write(self.style.SUCCESS('✓ Superusuário "admin" criado com sucesso!'))
        else:
            self.stdout.write(self.style.WARNING('! Superusuário "admin" já existe'))

        # Criar Professor
        if not Usuario.objects.filter(username='professor').exists():
            Usuario.objects.create_user(
                username='professor',
                email='professor@monitoria.com',
                password='prof123',
                first_name='Rafael',
                last_name='Araujo',
                is_professor=True,
                is_aluno=False
            )
            self.stdout.write(self.style.SUCCESS('✓ Professor "professor" criado com sucesso!'))
        else:
            self.stdout.write(self.style.WARNING('! Professor "professor" já existe'))

        # Criar Monitor
        if not Usuario.objects.filter(username='monitor').exists():
            Usuario.objects.create_user(
                username='monitor',
                email='monitor@monitoria.com',
                password='monitor123',
                first_name='Maria',
                last_name='Santos',
                is_monitor=True,
                is_aluno=True
            )
            self.stdout.write(self.style.SUCCESS('✓ Monitor "monitor" criado com sucesso!'))
        else:
            self.stdout.write(self.style.WARNING('! Monitor "monitor" já existe'))

        # Criar Aluno
        if not Usuario.objects.filter(username='aluno').exists():
            Usuario.objects.create_user(
                username='aluno',
                email='aluno@monitoria.com',
                password='aluno123',
                first_name='Marcelo',
                last_name='Morais',
                is_aluno=True
            )
            self.stdout.write(self.style.SUCCESS('✓ Aluno "aluno" criado com sucesso!'))
        else:
            self.stdout.write(self.style.WARNING('! Aluno "aluno" já existe'))

        self.stdout.write(self.style.SUCCESS('\n=== Usuários de teste criados com sucesso! ==='))
        self.stdout.write(self.style.SUCCESS('\nCredenciais de acesso:'))
        self.stdout.write('  Admin:     username: admin     | senha: admin123')
        self.stdout.write('  Professor: username: professor | senha: prof123')
        self.stdout.write('  Monitor:   username: monitor   | senha: monitor123')
        self.stdout.write('  Aluno:     username: aluno     | senha: aluno123')
