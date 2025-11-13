# Sistema de Monitoria Acadêmica

Sistema web desenvolvido em Django para gerenciar monitorias acadêmicas em instituições de ensino.

## 🚀 Tecnologias

- Python 3.13.5
- Django 5.2.8
- SQLite (desenvolvimento)

## 📋 Funcionalidades

### ✅ Funcionalidades Implementadas:
- **Autenticação Completa**: Login, logout e registro de usuários
- **Perfis de Usuário**: Admin, Professor, Monitor e Aluno com permissões diferenciadas
- **CRUD de Disciplinas**: Criar, visualizar, editar e excluir disciplinas (Professor/Admin)
- **CRUD de Monitorias**: Gerenciamento completo de sessões de monitoria (Monitor/Professor/Admin)
- **Sistema de Inscrição**: Alunos podem se inscrever e cancelar inscrições em monitorias
- **Listagem Pública**: Visualização de todas as monitorias disponíveis
- **Validações**: Verificação de vagas, datas, horários e duplicação de inscrições
- **Painel Administrativo**: Interface Django Admin customizada para gestão avançada
- **Interface Responsiva**: Design profissional com paleta azul e branco

## 🎨 Design

- Paleta de cores: Branco e Azul
- Interface limpa e profissional
- Responsiva

## 🔧 Instalação e Configuração

### 1. Ativar o ambiente virtual

**Windows (PowerShell):**
```powershell
venv\Scripts\python.exe
```

### 2. Instalar dependências

```bash
venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 3. Aplicar migrações

```bash
venv\Scripts\python.exe manage.py migrate
```

### 4. Criar usuários de teste

```bash
venv\Scripts\python.exe manage.py criar_usuarios_teste
```

### 5. Popular banco com dados de teste (opcional)

```bash
venv\Scripts\python.exe manage.py popular_dados_teste
```

Este comando criará:
- 4 disciplinas de exemplo
- 6 monitorias de exemplo
- 3 inscrições de exemplo

### 6. Iniciar o servidor

```bash
venv\Scripts\python.exe manage.py runserver
```

Acesse: http://127.0.0.1:8000/

## 👥 Usuários de Teste

| Perfil | Username | Senha | Email |
|--------|----------|-------|-------|
| Admin | admin | admin123 | admin@monitoria.com |
| Professor | professor | prof123 | professor@monitoria.com |
| Monitor | monitor | monitor123 | monitor@monitoria.com |
| Aluno | aluno | aluno123 | aluno@monitoria.com |

## 📁 Estrutura do Projeto

```
Sistema-de-Monitoria-Acadêmica/
├── core/              # Configurações do projeto
├── users/             # App de usuários
├── disciplina/        # App de disciplinas
├── monitoria/         # App de monitorias
├── manage.py          # Gerenciador Django
└── requirements.txt   # Dependências
```

## 🔐 Modelos de Dados

### Usuario
- Herda de `AbstractUser`
- Campos: `is_professor`, `is_aluno`, `is_monitor`
- Método `get_perfil()`: retorna o perfil principal do usuário

### Disciplina
- `nome`: Nome da disciplina
- `codigo`: Código único da disciplina
- `professor_responsavel`: ForeignKey para Usuario
- `descricao`: Descrição da disciplina
- `carga_horaria`: Carga horária total em horas
- `ativa`: Indica se está ativa

### Monitoria
- `titulo`: Título ou tema da monitoria
- `disciplina`: ForeignKey para Disciplina
- `monitor`: ForeignKey para Usuario
- `data`, `horario_inicio`, `horario_fim`: Agendamento
- `local`: Local onde ocorrerá
- `vagas`: Número total de vagas
- `ativa`: Indica se aceita inscrições
- Métodos: `get_vagas_ocupadas()`, `get_vagas_disponiveis()`, `tem_vagas()`, `esta_aberta_para_inscricao()`

### Inscricao
- `monitoria`: ForeignKey para Monitoria
- `aluno`: ForeignKey para Usuario
- `data_inscricao`: Data/hora da inscrição
- `presente`: Indica se o aluno compareceu
- `observacoes`: Observações sobre a participação
- Constraint: Um aluno não pode se inscrever duas vezes na mesma monitoria

## 📝 Status do Desenvolvimento

- [x] Etapa 1: Configuração inicial do projeto
- [x] Etapa 2: Modelo de usuário customizado
- [x] Etapa 3: Modelos Disciplina e Monitoria
- [x] Etapa 4: Painel administrativo
- [x] Etapa 5: Sistema de autenticação
- [x] Etapa 6: CRUD de Disciplinas
- [x] Etapa 7: CRUD de Monitorias
- [x] Etapa 8: Listagem pública de monitorias
- [x] Etapa 9: Sistema de inscrição
- [x] Etapa 10: Interface visual

✅ **Projeto 100% Completo!**

## 📄 Licença

Este projeto foi desenvolvido para fins educacionais.
