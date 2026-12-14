# iFound – Sistema de Achados e Perdidos

## Sobre o projeto

O iFound é um sistema web de gerenciamento de objetos perdidos e encontrados, desenvolvido com o objetivo de facilitar a comunicação entre estudantes e servidores do Instituto Federal de Educação, Ciência e Tecnologia do Rio Grande do Norte (IFRN), campus São Paulo do Potengi.

A plataforma permite que os usuários cadastrem objetos perdidos ou encontrados no ambiente acadêmico, visualizem publicações disponíveis e realizem solicitações para recuperar seus pertences. Dessa forma, busca tornar o processo de localização e devolução de objetos mais organizado, acessível e eficiente.

Este projeto foi desenvolvido como parte da formação técnica integrada em Informática para Internet, com o propósito de aplicar, na prática, os conhecimentos adquiridos durante o curso, utilizando tecnologias voltadas ao desenvolvimento de aplicações web.

## Funcionalidades

- Cadastro e autenticação de usuários;
- Login integrado ao SUAP;
- Cadastro de objetos perdidos e encontrados;
- Publicação de objetos com descrição, categoria e imagens;
- Visualização dos objetos disponíveis em um mural;
- Pesquisa e consulta de objetos cadastrados;
- Solicitação de recuperação de objetos;
- Envio de comprovantes ou descrição para identificação dos objetos;
- Acompanhamento das solicitações realizadas;
- Gerenciamento de objetos e solicitações;
- Área administrativa com recursos de gerenciamento;
- Controle de prazos para retirada dos objetos.

## Tecnologias Utilizadas

- Python 3.12;
- Django;
- JavaScript;
- HTML5;
- CSS3;
- Banco de dados: SQLite (desenvolvimento) e PostgreSQL (produção);
- Bootstrap;
- Bootstrap Icons;
- Pillow;
- Social Auth (integração com SUAP);
- Gunicorn;
- WhiteNoise.

## Pré-requisitos

Antes de iniciar a instalação, é necessário possuir:

- Python 3.12 ou superior;
- Git;
- Pip;
- Editor de código, como Visual Studio Code.

Para utilização com PostgreSQL, também será necessário possuir acesso a um servidor de banco de dados PostgreSQL.

## Instalação e Configuração

### 1. Clone o repositório

```bash
git clone https://github.com/DouglasSantosdaSilva/IFound-Sistema-de-Achados-e-Perdidos.git
```

Acesse a pasta do projeto:

```bash
cd IFound-Sistema-de-Achados-e-Perdidos
```

### 2. Crie e ative um ambiente virtual

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

Esse comando instalará as bibliotecas necessárias para o funcionamento do sistema.

### 4. Configure as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto para configurar as variáveis necessárias, incluindo:

- SECRET_KEY;
- DEBUG;
- ALLOWED_HOSTS;
- Credenciais de integração com o SUAP;
- Configurações do banco de dados.

Mantenha as credenciais e informações sensíveis fora do repositório.

### 5. Execute as migrações do banco de dados

```bash
python manage.py makemigrations
python manage.py migrate
```

Esse procedimento cria e atualiza as tabelas necessárias para o funcionamento do sistema.

### 6. (Opcional) Crie um superusuário

Para acessar o painel administrativo do Django:

```bash
python manage.py createsuperuser
```

### 7. Execute o servidor

```bash
python manage.py runserver
```

Acesse o sistema pelo navegador:

http://127.0.0.1:8000/

## Estrutura do Projeto

```text
IFound-Sistema-de-Achados-e-Perdidos/
│
├── .github/
│
├── config/
│   ├── __pycache__/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── docs/
│   ├── diagramas/
│   ├── prototipos/
│   └── README.md
│
├── brand/
│   ├── __pycache__/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── permissions.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── media/
│   ├── comprovantes/
│   ├── itens/
│   ├── logo/
│   └── perfil/
│
├── static/
│   ├── css/
│   ├── img/
│   ├── js/
│   ├── logo/
│   └── vendor/
│
├── templates/
│   ├── admin/
│   └── registration/
│
├── usuarios/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── manage.py
├── README.md
└── requirements.txt
```

## Acesso ao sistema

O iFound está disponível em ambiente de produção, hospedado na plataforma Microsoft Azure.

**Link de acesso:**

https://ifound-ifrn-spp-afbwhwerdebde9g2.brazilsouth-01.azurewebsites.net/

O ambiente online permite testar as funcionalidades da plataforma e avaliar sua utilização no contexto acadêmico.

## Implantação

O sistema utiliza o Microsoft Azure para hospedagem da aplicação web, com banco de dados PostgreSQL para armazenamento das informações em produção.

A integração com o GitHub Actions permite automatizar o processo de implantação a partir do repositório do projeto.

## Autores

- Francisco Douglas dos Santos;
- Fernanda Liliam Dias Ferreira.

## Instituição

- Instituto Federal de Educação, Ciência e Tecnologia do Rio Grande do Norte (IFRN);
- Campus São Paulo do Potengi;
- Curso Técnico Integrado em Informática para Internet.

## Orientador

- Ari Barreto de Oliveira.
