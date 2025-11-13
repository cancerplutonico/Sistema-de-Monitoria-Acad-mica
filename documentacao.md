Documentação do Projeto: Sistema de Monitoria Acadêmica

Tecnologia Principal: Django (Python)

Tema Visual: Claro (Branco e Azul)

1. Visão Geral do Projeto

Este projeto visa a criação de um sistema web completo para gerenciar o processo de monitoria acadêmica em uma instituição de ensino. O sistema permitirá o cadastro e autenticação de diferentes perfis de usuários (Admin, Professor, Aluno/Monitor), o gerenciamento (CRUD) de disciplinas e monitorias, e a inscrição de alunos nas sessões disponíveis.

1.1 Objetivos

Fornecer uma plataforma centralizada para a gestão de monitorias.

Automatizar o processo de inscrição de alunos.

Garantir segurança através de diferentes níveis de acesso (Autenticação).

1.2 Escopo do MVP (Produto Mínimo Viável)

Funcionalidade

Tipo

Descrição

Autenticação

Login

Login de Admin, Professor, Aluno/Monitor.

CRUD de Disciplinas

CRUD

Gerenciamento de Disciplinas (código, nome).

CRUD de Monitorias

CRUD

Criação e edição de sessões de monitoria (Disciplina, Monitor, Horário, Vagas).

Inscrição

Ação

Alunos podem se inscrever nas monitorias disponíveis.

Listagem

Consulta

Página pública listando todas as monitorias disponíveis.

2. Stack Tecnológico

Camada

Tecnologia

Detalhes

Backend/Framework

Django 4+

Framework Python robusto e escalável.

Banco de Dados

SQLite (Desenvolvimento) / PostgreSQL (Produção)

Padrão Django para desenvolvimento.

Frontend/Estilo

HTML, CSS Puro / Tailwind CSS

Sugerido usar um framework de CSS (ex: Tailwind) para agilizar o design responsivo.

Linguagem

Python 3+

Linguagem de desenvolvimento principal.

3. Modelagem de Dados (Esquema do Banco de Dados)

A modelagem de dados é crucial para um sistema Django. Utilizaremos três aplicativos principais (users, disciplina, monitoria) para manter a organização.

3.1 Modelos Principais

Aplicação

Modelo

Campos e Relacionamentos

Detalhes

users

Usuario (Custom User Model)

email, username, is_professor, is_aluno, is_monitor, is_admin.

Usaremos o AbstractUser do Django para customizar o modelo de usuário.

disciplina

Disciplina

nome (CharField), codigo (CharField, único), professor_responsavel (ForeignKey para Usuario).

O professor responsável gerencia a disciplina.

monitoria

Monitoria

disciplina (ForeignKey para Disciplina), monitor (ForeignKey para Usuario, filtrado por is_monitor=True), horario_inicio, horario_fim, data, vagas, vagas_ocupadas (Calculado/ReadOnly).

Representa uma sessão específica de monitoria.

monitoria

Inscricao

monitoria (ForeignKey para Monitoria), aluno (ForeignKey para Usuario, filtrado por is_aluno=True), data_inscricao (DateTimeField).

Tabela de relacionamento N:N (Muitos para Muitos) entre Aluno e Monitoria.

4. Design e Interface (Frontend)

O sistema deve transmitir uma sensação de profissionalismo, limpeza e seriedade acadêmica, seguindo a preferência por cores claras e o esquema Branco e Azul.

4.1 Paleta de Cores

Nome

Código Hex

Uso

Fundo Principal

#F8FAFC (Cinza muito claro/Quase branco)

Fundo das páginas, cards.

Destaque Primário

#1E40AF (Azul escuro institucional)

Botões principais, links ativos, cabeçalhos, barra de navegação.

Destaque Secundário

#3B82F6 (Azul mais claro/Ciano)

Fundo de botões hover, ícones, indicadores de status.

Texto

#1F2937 (Cinza escuro)

Corpo do texto.

Sucesso

#10B981 (Verde)

Mensagens de sucesso (ex: Inscrição realizada com sucesso).

4.2 Elementos Chave

Tipografia: Fonte limpa e legível (ex: Inter, Roboto).

Navegação (Nav Bar): Deve ser azul escura (#1E40AF) com texto e links brancos, e incluir o status de login do usuário.

Tabelas: Linhas alternadas em cores muito claras (ex: branco e #F3F4F6) para fácil leitura da lista de monitorias.

Cards de Monitoria: Utilizar cards em fundo branco com borda sutil para exibir cada monitoria. O status de vagas deve usar a cor primária ou secundária.

5. Roteiro de Desenvolvimento (Passo a Passo)

Passo 1: Configuração Inicial e Ambientes

Criar o Projeto Django: django-admin startproject core .

Criar Ambiente Virtual e Instalar Django: pip install django

Criar Apps: python manage.py startapp users, python manage.py startapp disciplina, python manage.py startapp monitoria

Configurar settings.py:

Adicionar os novos apps ao INSTALLED_APPS.

Definir o modelo de usuário customizado: AUTH_USER_MODEL = 'users.Usuario'.

Passo 2: Implementação do Modelo de Usuário

Definir o Modelo Usuario (em users/models.py):

from django.contrib.auth.models import AbstractUser
from django.db import models

class Usuario(AbstractUser):
    is_professor = models.BooleanField(default=False)
    is_aluno = models.BooleanField(default=True)
    is_monitor = models.BooleanField(default=False)
    # O campo is_staff do AbstractUser já serve para Admin


Fazer Migrações: python manage.py makemigrations users e python manage.py migrate.

Passo 3: Implementação de Disciplinas e Monitorias

Definir Modelos (em disciplina/models.py e monitoria/models.py):

Criar o modelo Disciplina com relacionamento com Usuario (Professor).

Criar os modelos Monitoria e Inscricao com os relacionamentos definidos na Seção 3.1.

Configurar Admin (em admin.py de cada app):

Registrar todos os modelos (Usuario, Disciplina, Monitoria, Inscricao) para permitir o CRUD básico via painel administrativo.

Fazer Migrações: python manage.py makemigrations e python manage.py migrate.

Passo 4: Implementação da Autenticação

URLs e Views: Configurar URLs e Views para login e logout usando as funcionalidades embutidas do Django.

Templates: Criar templates de login (login.html) e registro de usuário (se necessário).

Passo 5: Implementação dos CRUDs e Funcionalidades

CRUD de Disciplinas:

Criar Views baseadas em classes (ex: CreateView, UpdateView, ListView, DeleteView) para o modelo Disciplina.

Configurar URLs e Templates. Restringir acesso a Administradores/Professores.

CRUD de Monitorias:

Criar Views similares para o modelo Monitoria.

Restringir acesso a Monitores/Professores/Administradores.

Listagem de Monitorias (Página Pública):

Criar uma ListView para o modelo Monitoria que lista as sessões disponíveis, mostrando as vagas restantes (vagas - Inscricao.objects.filter(monitoria=self).count()).

Inscrição de Alunos:

Criar uma View (ex: EnrollView) que recebe o ID da monitoria e cria um objeto Inscricao para o usuário logado (Aluno).

6. Extras Opcionais

Filtro de Monitorias: Implementar formulários na ListView de monitorias para filtrar por disciplina ou professor.

Sistema de Mensagens: Criar um modelo Mensagem com campos remetente (Usuario), destinatario (Usuario), corpo (TextField) e timestamp. Implementar Views para envio e visualização de mensagens restritas aos envolvidos.