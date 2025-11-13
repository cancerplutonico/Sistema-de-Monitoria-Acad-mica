from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta, time
from users.models import Usuario
from disciplina.models import Disciplina
from monitoria.models import Monitoria, Inscricao


class Command(BaseCommand):
    help = 'Popula o banco de dados com dados de teste para disciplinas e monitorias'

    def handle(self, *args, **kwargs):
        # Buscar usuários
        try:
            professor = Usuario.objects.get(username='professor')
            monitor = Usuario.objects.get(username='monitor')
            aluno = Usuario.objects.get(username='aluno')
        except Usuario.DoesNotExist:
            self.stdout.write(self.style.ERROR('❌ Erro: Execute primeiro o comando criar_usuarios_teste'))
            return

        # Criar Disciplinas
        disciplinas_data = [
            {
                'nome': 'Cálculo Diferencial e Integral I',
                'codigo': 'MAT101',
                'descricao': 'Introdução ao cálculo diferencial e integral de funções de uma variável.',
                'carga_horaria': 80
            },
            {
                'nome': 'Algoritmos e Estruturas de Dados',
                'codigo': 'INF102',
                'descricao': 'Estudo de algoritmos fundamentais e estruturas de dados.',
                'carga_horaria': 80
            },
            {
                'nome': 'Física I',
                'codigo': 'FIS101',
                'descricao': 'Mecânica clássica e leis de Newton.',
                'carga_horaria': 60
            },
            {
                'nome': 'Banco de Dados',
                'codigo': 'INF201',
                'descricao': 'Modelagem e implementação de bancos de dados relacionais.',
                'carga_horaria': 60
            },
        ]

        disciplinas = []
        for disc_data in disciplinas_data:
            disciplina, created = Disciplina.objects.get_or_create(
                codigo=disc_data['codigo'],
                defaults={
                    'nome': disc_data['nome'],
                    'descricao': disc_data['descricao'],
                    'carga_horaria': disc_data['carga_horaria'],
                    'professor_responsavel': professor
                }
            )
            disciplinas.append(disciplina)
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Disciplina "{disciplina.nome}" criada'))
            else:
                self.stdout.write(self.style.WARNING(f'! Disciplina "{disciplina.nome}" já existe'))

        # Criar Monitorias
        hoje = timezone.now().date()
        monitorias_data = [
            {
                'disciplina': disciplinas[0],  # Cálculo I
                'titulo': 'Revisão de Derivadas',
                'descricao': 'Revisão de conceitos fundamentais de derivadas e suas aplicações.',
                'data': hoje + timedelta(days=3),
                'horario_inicio': time(14, 0),
                'horario_fim': time(16, 0),
                'local': 'Sala 201 - Bloco A',
                'vagas': 15
            },
            {
                'disciplina': disciplinas[0],  # Cálculo I
                'titulo': 'Integrais Definidas e Indefinidas',
                'descricao': 'Estudo e prática de técnicas de integração.',
                'data': hoje + timedelta(days=5),
                'horario_inicio': time(10, 0),
                'horario_fim': time(12, 0),
                'local': 'Sala 202 - Bloco A',
                'vagas': 20
            },
            {
                'disciplina': disciplinas[1],  # Algoritmos
                'titulo': 'Estruturas de Dados: Listas e Pilhas',
                'descricao': 'Implementação prática de listas encadeadas e pilhas.',
                'data': hoje + timedelta(days=2),
                'horario_inicio': time(16, 0),
                'horario_fim': time(18, 0),
                'local': 'Laboratório 1 - Bloco B',
                'vagas': 12
            },
            {
                'disciplina': disciplinas[1],  # Algoritmos
                'titulo': 'Algoritmos de Ordenação',
                'descricao': 'Análise e implementação de algoritmos de ordenação (QuickSort, MergeSort).',
                'data': hoje + timedelta(days=7),
                'horario_inicio': time(14, 0),
                'horario_fim': time(16, 0),
                'local': 'Laboratório 2 - Bloco B',
                'vagas': 10
            },
            {
                'disciplina': disciplinas[2],  # Física I
                'titulo': 'Leis de Newton - Exercícios',
                'descricao': 'Resolução de exercícios sobre as Leis de Newton e suas aplicações.',
                'data': hoje + timedelta(days=4),
                'horario_inicio': time(15, 0),
                'horario_fim': time(17, 0),
                'local': 'Sala 103 - Bloco C',
                'vagas': 18
            },
            {
                'disciplina': disciplinas[3],  # Banco de Dados
                'titulo': 'SQL Avançado e Otimização',
                'descricao': 'Consultas SQL complexas, índices e otimização de queries.',
                'data': hoje + timedelta(days=6),
                'horario_inicio': time(13, 0),
                'horario_fim': time(15, 0),
                'local': 'Laboratório 3 - Bloco B',
                'vagas': 15
            },
        ]

        monitorias = []
        for mon_data in monitorias_data:
            monitoria, created = Monitoria.objects.get_or_create(
                disciplina=mon_data['disciplina'],
                titulo=mon_data['titulo'],
                data=mon_data['data'],
                defaults={
                    'monitor': monitor,
                    'descricao': mon_data['descricao'],
                    'horario_inicio': mon_data['horario_inicio'],
                    'horario_fim': mon_data['horario_fim'],
                    'local': mon_data['local'],
                    'vagas': mon_data['vagas']
                }
            )
            monitorias.append(monitoria)
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Monitoria "{monitoria.titulo}" criada'))
            else:
                self.stdout.write(self.style.WARNING(f'! Monitoria "{monitoria.titulo}" já existe'))

        # Criar algumas inscrições de exemplo
        if monitorias:
            # Inscrever o aluno em algumas monitorias
            inscricoes_criar = monitorias[:3]  # Inscrever nas 3 primeiras monitorias
            for monitoria in inscricoes_criar:
                inscricao, created = Inscricao.objects.get_or_create(
                    monitoria=monitoria,
                    aluno=aluno
                )
                if created:
                    self.stdout.write(self.style.SUCCESS(f'✓ Aluno inscrito em "{monitoria.titulo}"'))
                else:
                    self.stdout.write(self.style.WARNING(f'! Aluno já estava inscrito em "{monitoria.titulo}"'))

        self.stdout.write(self.style.SUCCESS('\n=== Dados de teste criados com sucesso! ==='))
        self.stdout.write(self.style.SUCCESS(f'\n📚 {len(disciplinas)} disciplinas criadas'))
        self.stdout.write(self.style.SUCCESS(f'📝 {len(monitorias)} monitorias criadas'))
        self.stdout.write(self.style.SUCCESS(f'✍️  {min(3, len(monitorias))} inscrições de exemplo criadas'))
