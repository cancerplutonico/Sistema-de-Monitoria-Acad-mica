# Guia de Uso do Sistema de Monitoria Acadêmica

## 🎉 Bem-vindo!

O Sistema de Monitoria Acadêmica está **100% completo** e funcional. Este guia vai te ajudar a navegar e usar todas as funcionalidades.

---

## 🚀 Como Começar

### 1. Inicie o servidor
```bash
venv\Scripts\python.exe manage.py runserver
```

### 2. Acesse no navegador
```
http://127.0.0.1:8000/
```

---

## 👥 Usuários de Teste

| Perfil | Username | Senha | Email |
|--------|----------|-------|-------|
| **Admin** | admin | admin123 | admin@monitoria.com |
| **Professor** | professor | prof123 | professor@monitoria.com |
| **Monitor** | monitor | monitor123 | monitor@monitoria.com |
| **Aluno** | aluno | aluno123 | aluno@monitoria.com |

---

## 📚 Funcionalidades por Perfil

### 👨‍🎓 **Aluno**
O que você pode fazer:
- ✅ Ver lista de todas as monitorias disponíveis
- ✅ Ver detalhes de cada monitoria
- ✅ Inscrever-se em monitorias com vagas disponíveis
- ✅ Ver suas inscrições
- ✅ Cancelar inscrições

**Como usar:**
1. Faça login com usuário `aluno`
2. Na página inicial, veja todas as monitorias disponíveis
3. Clique em "Ver detalhes" para mais informações
4. Clique em "Inscrever-se" para confirmar sua participação
5. Acesse "Minhas Inscrições" no menu para gerenciar

### 👨‍🏫 **Monitor**
O que você pode fazer:
- ✅ Tudo que o aluno pode fazer
- ✅ Criar novas monitorias
- ✅ Editar suas monitorias
- ✅ Excluir suas monitorias
- ✅ Ver lista de inscritos

**Como usar:**
1. Faça login com usuário `monitor`
2. Clique em "Minhas Monitorias" no menu
3. Clique em "+ Nova Monitoria"
4. Preencha o formulário:
   - Título da monitoria
   - Disciplina
   - Data e horários
   - Local
   - Número de vagas
5. Clique em "Criar"

### 👨‍🏫 **Professor**
O que você pode fazer:
- ✅ Tudo que o monitor pode fazer
- ✅ Gerenciar disciplinas (CRUD completo)
- ✅ Ver todas as monitorias
- ✅ Editar/excluir qualquer monitoria

**Como usar:**
1. Faça login com usuário `professor`
2. Clique em "Disciplinas" no menu
3. Gerencie as disciplinas:
   - Criar nova disciplina
   - Editar disciplina existente
   - Ver detalhes e monitorias associadas
   - Excluir disciplina

### 👨‍💼 **Admin**
O que você pode fazer:
- ✅ Tudo que o professor pode fazer
- ✅ Acesso total ao Django Admin
- ✅ Gerenciar usuários
- ✅ Permissões completas no sistema

**Como usar:**
1. Faça login com usuário `admin`
2. Acesse `/admin/` para o painel administrativo
3. Gerencie todos os dados do sistema

---

## 🎯 Casos de Uso Comuns

### Criar uma Monitoria
1. Login como Monitor/Professor/Admin
2. Menu → "Minhas Monitorias"
3. Botão "+ Nova Monitoria"
4. Preencher formulário
5. Salvar

### Inscrever-se em uma Monitoria
1. Login como Aluno
2. Página inicial mostra todas as monitorias
3. Escolha uma monitoria
4. Clique em "Ver detalhes"
5. Botão "📝 Inscrever-se"

### Cancelar Inscrição
1. Login como Aluno
2. Menu → "Minhas Inscrições"
3. Encontre a monitoria
4. Botão "Cancelar"
5. Confirme

### Criar uma Disciplina
1. Login como Professor/Admin
2. Menu → "Disciplinas"
3. Botão "+ Nova Disciplina"
4. Preencher:
   - Nome
   - Código (único)
   - Professor responsável
   - Carga horária
5. Salvar

---

## 🔒 Regras de Negócio

### Monitorias
- ✅ Só podem ser criadas com data futura
- ✅ Horário de fim deve ser posterior ao de início
- ✅ Só aceitam inscrições se estiverem ativas
- ✅ Não aceitam inscrições se as vagas estiverem esgotadas
- ✅ Não aceitam inscrições após a data/hora de início

### Inscrições
- ✅ Um aluno não pode se inscrever duas vezes na mesma monitoria
- ✅ Só alunos podem se inscrever
- ✅ Validação automática de vagas disponíveis
- ✅ Aluno pode cancelar sua própria inscrição

### Disciplinas
- ✅ Código deve ser único
- ✅ Ao excluir, todas as monitorias associadas são excluídas
- ✅ Pode ter ou não professor responsável

---

## 🎨 Interface

### Paleta de Cores
- **Fundo**: Cinza muito claro (#F8FAFC)
- **Azul Primário**: #1E40AF (navbar, títulos)
- **Azul Secundário**: #3B82F6 (botões, links)
- **Verde**: #10B981 (sucesso)
- **Vermelho**: #EF4444 (erro)

### Componentes
- **Navbar**: Azul escuro, responsiva, mostra perfil do usuário
- **Cards**: Fundo branco com sombra sutil
- **Tabelas**: Linhas alternadas, hover effect
- **Botões**: Cores temáticas, hover effect
- **Badges**: Indicadores de status coloridos
- **Alertas**: Mensagens de feedback com ícones

---

## 🛠️ Comandos Úteis

### Criar dados de teste
```bash
# Criar usuários
venv\Scripts\python.exe manage.py criar_usuarios_teste

# Popular com dados de exemplo
venv\Scripts\python.exe manage.py popular_dados_teste
```

### Administração
```bash
# Criar superusuário personalizado
venv\Scripts\python.exe manage.py createsuperuser

# Acessar shell do Django
venv\Scripts\python.exe manage.py shell

# Ver migrações
venv\Scripts\python.exe manage.py showmigrations
```

---

## 📊 Estrutura de URLs

```
/                           → Listagem pública de monitorias
/login/                     → Página de login
/logout/                    → Logout
/registro/                  → Cadastro de novo usuário
/admin/                     → Painel administrativo Django

/disciplinas/               → Lista de disciplinas
/disciplinas/criar/         → Criar disciplina
/disciplinas/<id>/          → Detalhes da disciplina
/disciplinas/<id>/editar/   → Editar disciplina
/disciplinas/<id>/deletar/  → Excluir disciplina

/monitoria/<id>/            → Detalhes da monitoria
/minhas-monitorias/         → Monitorias do monitor
/monitoria/criar/           → Criar monitoria
/monitoria/<id>/editar/     → Editar monitoria
/monitoria/<id>/deletar/    → Excluir monitoria

/monitoria/<id>/inscrever/  → Inscrever-se
/minhas-inscricoes/         → Inscrições do aluno
/inscricao/<id>/cancelar/   → Cancelar inscrição
```

---

## 🔍 Dicas

### Para Alunos
- Inscreva-se cedo! As vagas são limitadas
- Verifique a data e horário antes de se inscrever
- Você pode cancelar sua inscrição a qualquer momento

### Para Monitores
- Preencha a descrição detalhada da monitoria
- Defina um número realista de vagas
- Informe o local claramente (sala, lab, link)
- Desative a monitoria se precisar cancelá-la

### Para Professores
- Mantenha as disciplinas atualizadas
- Associe-se como responsável das disciplinas que leciona
- Monitore as monitorias criadas pelos monitores

### Para Admins
- Use o Django Admin para operações em massa
- Verifique regularmente os logs de acesso
- Mantenha backup do banco de dados

---

## 🐛 Solução de Problemas

### "Não consigo me inscrever"
- Verifique se há vagas disponíveis
- Confirme que a monitoria está ativa
- Verifique se você já está inscrito
- Certifique-se de estar logado como aluno

### "Não vejo o menu de disciplinas"
- Este menu só aparece para Professor/Admin
- Faça logout e login com o perfil correto

### "Erro ao criar monitoria"
- Verifique se a data não é no passado
- Confirme que horário fim > horário início
- Selecione uma disciplina válida

---

## 📞 Suporte

Para dúvidas ou problemas:
1. Consulte este guia
2. Verifique o README.md
3. Revise a documentação.md original

---

## 🎓 Conclusão

O sistema está pronto para uso! Explore todas as funcionalidades e aproveite. 

**Próximos passos sugeridos:**
- Adicionar mais dados de teste
- Personalizar as disciplinas para sua instituição
- Convidar usuários reais para testar
- Configurar para produção quando estiver satisfeito

Bom uso! 🚀
