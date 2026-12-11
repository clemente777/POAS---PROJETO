# 🐾 Petonline24h — Sistema de Gerenciamento Veterinário

Sistema web desenvolvido para a disciplina **POAS**, com o objetivo de auxiliar no gerenciamento das atividades de uma clínica veterinária e de um pet shop.

O **Petonline24h** oferece recursos para gerenciamento de usuários, clientes, animais, veterinários, agendamentos, atendimentos, vacinas, produtos, estoque, carrinho de compras e pedidos.

A aplicação utiliza uma arquitetura composta por uma API REST desenvolvida com **Python e FastAPI**, um frontend desenvolvido com **React e Vite** e um banco de dados **MySQL**.

O projeto também conta com autenticação, recuperação de senha por e-mail, controle de acesso por perfil, dashboard estatístico, interface responsiva e recursos de Progressive Web App (PWA), permitindo a instalação em dispositivos compatíveis.

---

## 📑 Sumário

- [Integrantes](#-integrantes)
- [Objetivos do Projeto](#-objetivos-do-projeto)
- [Tecnologias Utilizadas](#-tecnologias-utilizadas)
- [Arquitetura do Sistema](#-arquitetura-do-sistema)
- [Estrutura do Projeto](#-estrutura-do-projeto)
- [Pré-requisitos](#-pré-requisitos)
- [Configuração do Backend](#-configuração-do-backend)
- [Banco de Dados](#-banco-de-dados)
- [Documentação da API](#-documentação-da-api)
- [Configuração do Frontend](#-configuração-do-frontend)
- [Funcionalidades](#-funcionalidades-do-sistema)
- [Autenticação e Segurança](#-autenticação-e-segurança)
- [Recuperação de Senha](#-recuperação-de-senha)
- [Acesso pela Rede Local](#-acesso-pela-rede-local-computador-e-celular)
- [Responsividade](#-responsividade-da-interface)
- [Progressive Web App (PWA)](#-progressive-web-app-pwa)
- [Testes Automatizados](#-testes-automatizados)
- [Qualidade e Padronização de Código](#-qualidade-e-padronização-de-código)
- [Solução de Problemas](#-solução-de-problemas)
- [Cronograma](#-cronograma-do-projeto)
- [Considerações Finais](#-considerações-finais)

---

## 👥 Integrantes

- Kaik Emanuel
- Isaac Fonseca
- Bruno Ildo
- Weslley Wender

---

## 🎯 Objetivos do Projeto

O Petonline24h foi desenvolvido com o propósito de centralizar e facilitar o gerenciamento das atividades de uma clínica veterinária.

Entre os principais objetivos estão:

- Organizar o cadastro e o gerenciamento de usuários.
- Facilitar o controle de clientes e seus animais.
- Gerenciar agendamentos e atendimentos veterinários.
- Registrar vacinas e aplicações.
- Controlar produtos e estoque.
- Permitir o gerenciamento de carrinhos e pedidos.
- Disponibilizar informações administrativas por meio de dashboards.
- Garantir controle de acesso conforme o perfil do usuário.
- Permitir que os usuários recuperem o acesso à conta por e-mail.
- Permitir o acesso por computadores, celulares e tablets.
- Oferecer a possibilidade de instalação como aplicativo web por meio de PWA.

---

## 🚀 Tecnologias Utilizadas

### Backend

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem de programação do backend. |
| FastAPI | Desenvolvimento da API REST. |
| SQLAlchemy | Mapeamento objeto-relacional e comunicação com o banco de dados. |
| MySQL | Armazenamento persistente das informações. |
| Pwdlib | Hash e verificação de senhas. |
| JWT | Autenticação baseada em tokens. |
| Uvicorn | Servidor ASGI utilizado para executar a API. |
| Swagger/OpenAPI | Documentação e testes dos endpoints. |
| Pytest | Execução de testes automatizados. |
| Alembic | Gerenciamento de migrações do banco de dados. |
| smtplib | Envio dos e-mails de recuperação de senha por SMTP. |
| Ruff | Análise estática e formatação do código Python. |

### Frontend

| Tecnologia | Finalidade |
|---|---|
| React | Construção da interface de usuário. |
| JavaScript | Linguagem utilizada no frontend. |
| Vite | Ferramenta de desenvolvimento e compilação. |
| Axios | Comunicação HTTP com o backend. |
| CSS | Estilização e responsividade. |
| Recharts | Construção de gráficos estatísticos. |
| Lucide React | Biblioteca de ícones. |
| React Router | Gerenciamento das rotas da aplicação. |
| Leaflet / React Leaflet | Mapa da área de atendimento exibido na página inicial. |
| vite-plugin-pwa | Integração dos recursos PWA e geração do Service Worker. |
| Workbox | Gerenciamento do pré-cache de recursos estáticos. |
| ESLint | Análise estática do código JavaScript e React. |
| Prettier | Padronização da formatação do código. |

### Banco de Dados

- MySQL.
- SQLAlchemy.
- Alembic.

---

## 🏗️ Arquitetura do Sistema

O projeto utiliza uma arquitetura dividida em frontend, backend e banco de dados.

Cada parte possui responsabilidades específicas.

### 1. Frontend

Desenvolvido em React, é responsável pela apresentação visual e pela interação com os usuários.

Suas responsabilidades incluem:

- Exibir páginas e componentes.
- Apresentar formulários.
- Realizar validações de interface.
- Enviar requisições HTTP.
- Exibir os dados retornados pela API.
- Controlar a navegação entre as páginas.
- Adaptar a interface a diferentes tamanhos de tela.

### 2. Backend

Desenvolvido com FastAPI, é responsável pelo processamento das solicitações e pelas regras de negócio.

Suas responsabilidades incluem:

- Receber requisições HTTP.
- Validar informações.
- Autenticar usuários.
- Verificar permissões.
- Executar regras de negócio.
- Consultar e atualizar informações no banco de dados.
- Retornar respostas ao frontend.

A estrutura do backend utiliza separação entre rotas, schemas, serviços, implementações de serviços, repositórios e modelos.

### 3. Banco de Dados

O MySQL é responsável pelo armazenamento persistente das informações do sistema.

O acesso aos dados é realizado pelo backend, utilizando SQLAlchemy.

O frontend e os dispositivos dos usuários não acessam diretamente o banco de dados.

### 4. Fluxo de comunicação

O funcionamento geral pode ser representado da seguinte maneira:

```text
┌─────────────────────────────┐
│          USUÁRIO            │
│    Computador ou Celular    │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│          FRONTEND           │
│         React + Vite        │
│                             │
│  Páginas, formulários,      │
│  componentes e dashboards   │
└──────────────┬──────────────┘
               │
               │ Requisições HTTP
               │ Axios + JWT
               ▼
┌─────────────────────────────┐
│          BACKEND            │
│           FastAPI           │
│                             │
│  Rotas, serviços, regras    │
│  de negócio e repositórios  │
└──────────────┬──────────────┘
               │
               │ SQLAlchemy
               ▼
┌─────────────────────────────┐
│        BANCO DE DADOS       │
│            MySQL            │
└─────────────────────────────┘
```

---

## 📁 Estrutura do Projeto

A organização principal do repositório é apresentada abaixo:

```text
POAS---PROJETO/
│
├── backend/
│   ├── auth/
│   ├── database/
│   ├── models/
│   ├── repositories/
│   ├── routes/
│   ├── schemas/
│   ├── services/
│   │   └── implementations/
│   └── ...
│
├── alembic/
│   ├── env.py
│   └── versions/
│
├── frontend/
│   ├── public/
│   │   ├── apple-touch-icon.png
│   │   ├── icon-192.png
│   │   ├── icon-512.png
│   │   └── manifest.webmanifest
│   │
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   ├── contexts/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── index.css
│   │   ├── responsive.css
│   │   ├── main.jsx
│   │   └── App.jsx
│   │
│   ├── index.html
│   ├── package.json
│   ├── package-lock.json
│   └── vite.config.js
│
├── tests/
│
├── main.py
├── alembic.ini
├── pytest.ini
├── requirements.txt
├── README.md
├── .env.example
└── .env (configuração local, não versionada)
```

**Observação:** a estrutura apresenta os diretórios e arquivos principais. Outros arquivos e subdiretórios podem existir no projeto.

---

## 💻 Pré-requisitos

Antes de executar o sistema, é necessário possuir:

- Python instalado.
- Node.js e npm instalados.
- MySQL instalado e em execução.
- Git para clonar e atualizar o repositório.
- Um navegador moderno.
- Editor de código, como Visual Studio Code.

Também é necessário ter acesso às dependências listadas nos arquivos `requirements.txt` e `frontend/package.json`.

---

## ⚙️ Configuração do Backend

### 1. Obter o projeto

Caso ainda não tenha o repositório em seu computador:

```bash
git clone https://github.com/clemente777/POAS---PROJETO.git
```

Entre na pasta do projeto:

```bash
cd POAS---PROJETO
```

### 2. Criar o ambiente virtual

Na raiz do projeto, execute:

```bash
python -m venv venv
```

### 3. Ativar o ambiente virtual

**Windows — PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows — CMD:**

```cmd
venv\Scripts\activate
```

Após a ativação, o terminal deverá indicar que o ambiente virtual está ativo.

### 4. Instalar as dependências

Execute:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Configurar as variáveis de ambiente

O backend lê as configurações do arquivo `.env`, na raiz do projeto.

Copie o modelo e preencha com os seus dados:

**Windows — CMD:**

```cmd
copy .env.example .env
```

**Linux / macOS / Git Bash:**

```bash
cp .env.example .env
```

Variáveis do banco de dados:

```env
DB_USER=root
DB_PASSWORD=sua_senha
DB_HOST=localhost
DB_PORT=3306
DB_DATABASE=veterinaria
```

Opcionalmente, `DATABASE_URL` pode substituir as cinco variáveis acima, conforme a configuração do backend.

Variáveis da recuperação de senha:

```env
FRONTEND_URL=http://localhost:5173
SMTP_HOST=smtp.gmail.com
SMTP_PORT=465
SMTP_USER=seuemail@gmail.com
SMTP_PASSWORD=sua_senha_de_app
SMTP_FROM=PetOnline 24h <seuemail@gmail.com>
```

`SMTP_USER` é a conta que envia as mensagens. No Gmail, `SMTP_PASSWORD` deve ser uma **senha de app**, e não a senha normal da conta.

Sem `SMTP_HOST`, nenhum e-mail é enviado. No ambiente de desenvolvimento, o link de redefinição pode ser apresentado no terminal do backend, conforme a implementação.

`FRONTEND_URL` é o endereço usado para montar o link de recuperação enviado por e-mail.

**Chave do JWT:** verifique a configuração de `SECRET_KEY` em `backend/auth/token.py`. Se estiver definida diretamente no código, mova-a para uma variável de ambiente antes de qualquer uso em produção. Utilize um valor longo e aleatório.

Para gerar uma chave:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

**Importante:** o `.env` contém senhas e outras informações privadas. Não o envie para o GitHub.

Se ele já tiver sido versionado anteriormente, remova-o do controle de versão sem apagar o arquivo local:

```bash
git rm --cached .env
git commit -m "chore: remove .env do repositorio"
```

### 6. Preparar o banco de dados

Crie o banco `veterinaria` e aplique as migrações:

```bash
alembic upgrade head
```

Esse passo cria as tabelas definidas pelas migrações. Deve ser executado antes de iniciar o backend e sempre que o projeto for atualizado com `git pull`.

Se o banco já possuir tabelas, leia antes a seção [Banco de Dados](#-banco-de-dados).

### 7. Iniciar o backend

Na raiz do projeto, execute:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

O parâmetro `--host 0.0.0.0` permite que o servidor aceite conexões pelas interfaces de rede do computador.

O parâmetro `--reload` reinicia o servidor automaticamente quando são detectadas alterações nos arquivos durante o desenvolvimento.

A API estará disponível em:

```text
http://127.0.0.1:8000
```

Para encerrar o servidor, pressione `CTRL + C`.

---

## 🗄️ Banco de Dados

O projeto utiliza MySQL para armazenar os dados da aplicação.

### Configuração inicial

1. Instale e inicie o MySQL.
2. Crie o banco de dados `veterinaria`, caso ainda não exista:

```sql
CREATE DATABASE veterinaria
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

3. Configure `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT` e `DB_DATABASE` no `.env`.
4. Na raiz do projeto, com o ambiente virtual ativado, aplique as migrações:

```bash
alembic upgrade head
```

Para conferir o resultado:

```bash
alembic current
```

### Migrações com Alembic

As tabelas são definidas pelos modelos em `backend/models/` e as alterações de estrutura ficam registradas em `alembic/versions/`.

O Alembic guarda no próprio banco a versão em que ele está, na tabela `alembic_version`.

Ao executar `alembic upgrade head`, ele aplica somente as migrações que ainda não foram aplicadas.

#### Comandos principais

```bash
alembic current
alembic heads
alembic history
alembic upgrade head
alembic downgrade -1
```

| Comando | Finalidade |
|---|---|
| `alembic current` | Mostra a versão atual do banco. |
| `alembic heads` | Mostra as últimas migrações existentes no código. |
| `alembic history` | Exibe o histórico de migrações. |
| `alembic upgrade head` | Aplica todas as migrações pendentes. |
| `alembic downgrade -1` | Desfaz a última migração aplicada, quando suportado pela migração. |

#### Fluxo normal

1. Crie o banco vazio `veterinaria`.
2. Com o ambiente virtual ativado, na raiz do projeto, execute:

```bash
alembic upgrade head
```

3. Inicie o backend.

Execute `alembic upgrade head` antes de iniciar o backend sempre que baixar uma versão nova do projeto.

#### Criar uma nova migração

Depois de criar ou alterar um modelo em `backend/models/`:

```bash
alembic revision --autogenerate -m "descricao da alteracao"
alembic upgrade head
```

Abra o arquivo gerado em `alembic/versions/` e confirme que o `upgrade()` contém apenas as operações esperadas antes de aplicá-lo.

#### Quando `alembic upgrade head` pode dar erro

| Situação | Erro típico | Possível solução |
|---|---|---|
| A tabela já existe no banco e a migração tenta criá-la | `Table '...' already exists` | Verificar a versão do banco e o histórico de migrações. |
| O banco possui tabelas, mas `alembic_version` está vazia | Erro de tabela existente | Avaliar se o banco corresponde a uma revisão e utilizar `alembic stamp` somente se for seguro. |
| A revisão não existe no diretório de migrações | `Can't locate revision` | Atualizar o projeto e conferir os arquivos em `alembic/versions/`. |
| Existem duas migrações finais | `Multiple head revisions are present` | Avaliar a criação de uma migração de junção com `alembic merge heads`. |
| `down_revision` está incorreto | Cadeia de migrações quebrada | Corrigir a referência para a revisão anterior correta. |
| Credenciais incorretas | `Access denied` | Conferir as variáveis do `.env`. |

#### Banco que já tem tabelas

Use este caminho quando o banco foi criado antes pelo `create_all` ou por outro procedimento e o Alembic ainda não o conhece.

**Caso A — o banco já está igual ao código.**

Se tiver certeza de que todas as tabelas e estruturas correspondem à revisão atual:

```bash
alembic stamp head
```

**Caso B — o banco está atrasado em relação ao código.**

Identifique a última revisão que o banco realmente representa:

```bash
alembic history
```

Depois, marque a revisão correspondente e aplique as migrações restantes:

```bash
alembic stamp ID_DA_REVISAO
alembic upgrade head
```

**Caso C — uma tabela já existe.**

Verifique a estrutura da tabela, a migração responsável e o histórico do banco antes de alterar qualquer coisa. Não apague tabelas ou dados sem confirmar que podem ser descartados.

> O comando `alembic stamp` altera somente o registro de versão do Alembic. Ele não cria nem modifica tabelas. Utilize-o apenas quando tiver certeza de que o banco corresponde à revisão informada.

#### Recomeçar do zero

Somente em ambiente de desenvolvimento e quando não houver dados importantes:

```sql
DROP DATABASE veterinaria;

CREATE DATABASE veterinaria
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

Depois:

```bash
alembic upgrade head
```

**Nunca execute esse procedimento em um banco com dados reais.**

#### Importante: o schema deve ser controlado pelo Alembic

As tabelas devem ser criadas e alteradas por migrações.

Verifique se não há chamadas indevidas a `Base.metadata.create_all()` durante a inicialização da aplicação. O uso simultâneo de criação automática e migrações pode gerar divergências entre o banco e o histórico do Alembic.

### Tabela relacionada à recuperação de senha

| Tabela | Finalidade |
|---|---|
| `redefinicoes_senha` | Armazena o hash dos tokens de recuperação, a validade e o estado de utilização. |

---

## 🌐 Documentação da API

O FastAPI disponibiliza documentação interativa por meio do Swagger e do ReDoc.

Depois de iniciar o backend, acesse:

### Swagger

```text
http://127.0.0.1:8000/docs
```

### ReDoc

```text
http://127.0.0.1:8000/redoc
```

A documentação permite:

- Visualizar os endpoints.
- Consultar os métodos HTTP.
- Verificar parâmetros e schemas.
- Consultar os formatos das requisições.
- Visualizar as respostas da API.
- Realizar testes diretamente pelo navegador.

---

## ⚛️ Configuração do Frontend

### 1. Abrir outro terminal

Mantenha o backend em execução e abra um segundo terminal.

### 2. Acessar a pasta do frontend

```bash
cd frontend
```

Caso esteja na raiz do projeto, esse comando será suficiente.

### 3. Instalar as dependências

```bash
npm install
```

O npm utilizará o `package.json` e o `package-lock.json` para instalar as dependências necessárias.

### 4. Iniciar o frontend

Para executar o servidor de desenvolvimento:

```bash
npm run dev -- --host 0.0.0.0
```

O frontend estará disponível no computador em:

```text
http://localhost:5173
```

O endereço também poderá ser acessado por outros dispositivos conectados à rede local, utilizando o IP do computador, desde que a rede permita a comunicação.

Para encerrar o servidor, pressione `CTRL + C`.

---

## 🐾 Funcionalidades do Sistema

### 🐶 Gerenciamento de Animais

- Cadastro de animais.
- Consulta de animais cadastrados.
- Atualização das informações.
- Exclusão de registros, conforme as permissões.
- Histórico dos animais.
- Associação dos animais aos clientes.

### 👨‍⚕️ Gerenciamento de Veterinários

- Cadastro de veterinários.
- Controle de acesso por perfil.
- Gerenciamento dos usuários veterinários.
- Associação dos veterinários aos atendimentos e agendamentos, conforme as regras do sistema.

### 👥 Gerenciamento de Clientes

- Cadastro de clientes.
- Consulta de clientes.
- Atualização de informações permitidas.
- Busca de registros.
- Validação de CPF.
- Validação de e-mail.
- Associação dos clientes aos animais.

### 📅 Agendamentos

- Cadastro de agendamentos.
- Consulta de horários.
- Atualização de informações.
- Cancelamento de agendamentos, conforme as regras do sistema.
- Consulta de agendamentos futuros.
- Controle de status.
- Organização dos horários de atendimento.

### 🩺 Atendimentos

- Registro de atendimentos.
- Consulta do histórico.
- Registro de diagnósticos.
- Controle de status.
- Associação dos atendimentos aos animais e veterinários.

### 💉 Vacinas

- Cadastro de vacinas.
- Consulta de vacinas.
- Registro de aplicações.
- Histórico de aplicações.
- Associação das aplicações aos animais.

### 📦 Produtos e Estoque

- Cadastro de produtos.
- Consulta de produtos.
- Atualização de informações.
- Controle de quantidades.
- Gerenciamento de estoque.
- Identificação de produtos com estoque baixo ou zerado.

### 🛒 Carrinho e Pedidos

- Gerenciamento do carrinho.
- Adição de produtos.
- Remoção de produtos.
- Atualização de quantidades.
- Verificação de estoque.
- Finalização de compras.
- Registro de pedidos.

### 🔑 Recuperação de Senha

- Link "Esqueci minha senha" na tela de login.
- Envio de link de redefinição por e-mail, quando o SMTP está configurado.
- Link de uso único, com validade de 30 minutos.
- Tela para criar a nova senha.

Os detalhes estão na seção [Recuperação de Senha](#-recuperação-de-senha).

### 📊 Dashboard

O sistema apresenta informações estatísticas para acompanhamento das atividades.

Entre os indicadores disponíveis estão:

- Total de usuários.
- Total de clientes.
- Total de animais.
- Total de produtos.
- Total de atendimentos.
- Total de agendamentos.
- Valor total do estoque.
- Produtos sem estoque.
- Produtos com estoque baixo.
- Animal mais velho.
- Cliente com mais animais.
- Média de idade dos animais.
- Agendamentos do dia.
- Agendamentos futuros.
- Gráficos estatísticos.

As informações apresentadas variam conforme o perfil e as permissões do usuário.

---

## 🔐 Autenticação e Segurança

O Petonline24h possui autenticação e controle de acesso para proteger as funcionalidades e os dados da aplicação.

### Autenticação JWT

A autenticação utiliza tokens JWT para identificar usuários durante as requisições protegidas.

Após o login:

1. O usuário envia suas credenciais.
2. O backend verifica as informações.
3. A API retorna um token de autenticação.
4. O frontend armazena as informações necessárias à sessão.
5. As requisições protegidas enviam o token no cabeçalho HTTP.

Exemplo do cabeçalho:

```http
Authorization: Bearer SEU_TOKEN
```

### Perfis de acesso

O sistema trabalha com os seguintes perfis:

| Perfil | Descrição |
|---|---|
| Administrador | Acesso às funcionalidades administrativas autorizadas. |
| Veterinário | Acesso às funcionalidades veterinárias autorizadas. |
| Cliente | Acesso às funcionalidades destinadas aos clientes. |

### Outros recursos de segurança

- Hash de senhas.
- Recuperação de senha por e-mail com link de uso único.
- Alteração de senha pelo usuário autenticado (`PUT /usuarios/me/senha`).
- Validação dos dados recebidos.
- Controle de permissões.
- Proteção de rotas.
- Encerramento de sessão.
- Revogação de tokens, conforme a implementação do backend.
- Separação entre autenticação e regras de negócio.

---

## 🔑 Recuperação de Senha

Quem esquece a senha pode criar uma nova por conta própria, usando o e-mail cadastrado.

### 1. Fluxo

1. Na tela de login, o usuário clica em **Esqueci minha senha** (`/esqueci-senha`) e informa o e-mail.
2. O backend gera um token aleatório, salva somente o hash dele e envia um link por e-mail.
3. O usuário abre o link (`/redefinir-senha?token=...`). A tela confere se o link ainda é válido.
4. O usuário informa a nova senha e a confirmação.
5. O backend troca a senha, invalida o link e o usuário é levado de volta ao login.

### 2. Endpoints

| Método | Rota | Descrição |
|---|---|---|
| `POST` | `/senha/esqueci` | Recebe o e-mail e solicita o envio do link. |
| `POST` | `/senha/validar-token` | Informa se o link ainda é válido. |
| `POST` | `/senha/redefinir` | Recebe o token e a nova senha e atualiza a senha do usuário. |

### 3. Regras de segurança

- O token é aleatório (`secrets.token_urlsafe`), de uso único e expira em 30 minutos.
- Apenas o hash SHA-256 do token é gravado no banco, na tabela `redefinicoes_senha`.
- A resposta de `/senha/esqueci` é igual exista ou não o e-mail, para não revelar quem possui conta.
- Um novo pedido invalida os links anteriores do mesmo usuário.
- Há um intervalo mínimo de 60 segundos entre pedidos do mesmo usuário.
- O e-mail é enviado em segundo plano; falhas de envio são registradas no terminal do backend.
- A nova senha deve ter de 6 a 128 caracteres.

**Limitação:** os tokens JWT de sessões já abertas podem continuar válidos até expirarem, conforme a implementação da autenticação.

### 4. Configuração do envio de e-mail

Defina as variáveis no `.env` e reinicie o backend:

```env
FRONTEND_URL=http://localhost:5173
SMTP_HOST=smtp.gmail.com
SMTP_PORT=465
SMTP_USER=seuemail@gmail.com
SMTP_PASSWORD=sua_senha_de_app
SMTP_FROM=PetOnline 24h <seuemail@gmail.com>
```

| Variável | Descrição |
|---|---|
| `FRONTEND_URL` | Endereço do frontend usado para montar o link do e-mail. |
| `SMTP_HOST` | Servidor SMTP. Se estiver vazio, nenhum e-mail será enviado. |
| `SMTP_PORT` | Porta do servidor SMTP. `465` utiliza SSL direto; `587` normalmente utiliza STARTTLS. |
| `SMTP_USER` / `SMTP_PASSWORD` | Credenciais da conta que envia os e-mails. |
| `SMTP_FROM` | Remetente exibido, quando configurado. |
| `SMTP_TLS` | Configuração opcional de STARTTLS, conforme a implementação do serviço. |

**Gmail:** `SMTP_PASSWORD` deve ser uma senha de app, e não a senha normal da conta. A criação de senha de app depende das configurações de segurança da conta Google.

**Rede local:** ao testar pelo celular, `FRONTEND_URL` deve utilizar um endereço que o celular consiga acessar no computador, por exemplo:

```env
FRONTEND_URL=http://IP_DO_COMPUTADOR:5173
```

O endereço IP deve ser substituído pelo IPv4 atual do computador.

### 5. Arquivos da funcionalidade

| Camada | Arquivo |
|---|---|
| Modelo | `backend/models/redefinicao_senha_model.py` |
| Repositório | `backend/repositories/redefinicao_senha_repository.py` |
| Serviço | `backend/services/implementations/redefinicao_senha_service_impl.py` |
| E-mail | `backend/services/implementations/email_service_impl.py` |
| Schemas | `backend/schemas/redefinicao_senha_schema.py` |
| Rotas | `backend/routes/senha_routes.py` |
| Migração | `alembic/versions/b7c1d2e3f405_cria_tabela_redefinicoes_senha.py` |
| Telas | `frontend/src/pages/EsqueciSenha/` e `frontend/src/pages/RedefinirSenha/` |

---

## 📱 Acesso pela Rede Local (Computador e Celular)

O Petonline24h pode ser acessado por outros dispositivos conectados à mesma rede local, como celulares, tablets e computadores.

Essa configuração permite utilizar a aplicação pelo navegador do celular enquanto o frontend e o backend permanecem em execução no computador.

### 1. Como funciona?

O computador funciona como servidor da aplicação.

O celular acessa a interface React por meio do endereço IP do computador. Quando o usuário realiza uma operação, o frontend envia uma requisição ao FastAPI, que processa os dados e se comunica com o MySQL.

O fluxo é:

```text
CELULAR
   |
   | Acesso pelo navegador
   v
FRONTEND REACT
   |
   | Requisições HTTP
   v
BACKEND FASTAPI
   |
   | Consultas e operações
   v
BANCO DE DADOS MYSQL
```

O celular não precisa ter Python, Node.js ou MySQL instalados. Esses serviços continuam sendo executados no computador.

### 2. Configuração do backend

O servidor precisa aceitar conexões externas:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

O CORS também precisa autorizar a origem do frontend.

Exemplo de configuração:

```python
allow_origins=[
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://IP_DO_COMPUTADOR:5173",
]
```

Substitua `IP_DO_COMPUTADOR` pelo endereço IPv4 atual do computador.

A configuração precisa corresponder às origens utilizadas pelo frontend.

O projeto também possui uma expressão regular para permitir origens de redes privadas nas portas `5173` e `4173`, conforme a configuração do `main.py`.

### 3. Configuração do frontend

No arquivo `frontend/vite.config.js`, o servidor de desenvolvimento utiliza:

```javascript
server: {
  host: true,
  port: 5173,
}
```

Isso permite que o Vite aceite conexões externas pela rede local.

### 4. Comunicação dinâmica com a API

No arquivo `frontend/src/services/api.js`, a URL da API utiliza uma configuração dinâmica equivalente a:

```javascript
export const API_URL =
  import.meta.env.VITE_API_URL ||
  `${window.location.protocol}//${window.location.hostname}:8000`;
```

Essa configuração utiliza o protocolo e o nome do host acessado pelo navegador e define a porta `8000` para a API, quando não existe uma URL específica configurada pela variável de ambiente.

Exemplos:

| Dispositivo | Frontend | Backend |
|---|---|---|
| Computador | `http://localhost:5173` | `http://localhost:8000` |
| Celular | `http://IP_DO_COMPUTADOR:5173` | `http://IP_DO_COMPUTADOR:8000` |

O Axios também é utilizado para enviar as requisições e incluir o token JWT nas operações autenticadas, conforme a configuração da aplicação.

### 5. Como descobrir o IP do computador?

No Windows, abra o PowerShell ou CMD e execute:

```cmd
ipconfig
```

Procure o endereço IPv4 correspondente à conexão de rede utilizada.

O endereço pode mudar conforme a rede ou a configuração do roteador. Portanto, consulte o `ipconfig` sempre que precisar confirmar o IP atual.

### 6. Como acessar pelo celular?

1. Conecte o computador à rede local por Ethernet (cabo) ou Wi-Fi.
2. Conecte o celular ao Wi-Fi dessa rede.
3. Verifique se a rede permite a comunicação entre os dispositivos.
4. Inicie o backend.
5. Inicie o frontend com `npm run dev -- --host 0.0.0.0`.
6. Descubra o IPv4 do computador.
7. Abra o navegador do celular.
8. Digite:

```text
http://IP_DO_COMPUTADOR:5173
```

Para consultar a documentação da API pelo celular:

```text
http://IP_DO_COMPUTADOR:8000/docs
```

**Importante:** não é obrigatório que o computador e o celular estejam conectados por Wi-Fi. O computador pode utilizar cabo Ethernet enquanto o celular utiliza Wi-Fi, desde que ambos consigam se comunicar pela rede local.

### 7. Requisitos e observações

- Os dispositivos precisam conseguir se comunicar pela rede local.
- A rede deve permitir comunicação entre dispositivos.
- O firewall do Windows precisa permitir as conexões necessárias.
- O IP pode mudar quando o computador se conecta a outra rede ou recebe outro endereço.
- Caso o IP mude, atualize as configurações necessárias.
- O celular não acessa diretamente o MySQL.
- Os serviços do computador precisam permanecer em execução durante o acesso pela rede local.

**Importante:** o acesso por rede local não representa uma hospedagem pública. Para acessar o sistema de qualquer lugar pela internet, será necessário hospedar o frontend e o backend em servidores acessíveis externamente e configurar a comunicação entre eles.

---

## 📱 Responsividade da Interface

O Petonline24h possui uma interface responsiva, desenvolvida para adaptar a apresentação do sistema a diferentes tamanhos de tela.

O objetivo da responsividade é proporcionar uma experiência adequada tanto em computadores quanto em celulares e tablets.

### 1. Arquivo de responsividade

O projeto utiliza o arquivo:

```text
frontend/src/responsive.css
```

Ele contém regras CSS que modificam a apresentação dos componentes conforme a largura disponível.

O arquivo é importado globalmente pelo ponto de entrada do React, conforme a configuração do frontend.

### 2. Media Queries

As media queries permitem aplicar estilos específicos conforme o tamanho da tela.

Exemplo:

```css
@media (max-width: 768px) {
  /* Ajustes para celulares e tablets */
}
```

Para telas ainda menores:

```css
@media (max-width: 640px) {
  /* Ajustes adicionais */
}
```

### 3. Adaptações da interface

| Elemento | Adaptação |
|---|---|
| Menu lateral | Ajustes para navegação em telas menores. |
| Conteúdo principal | Melhor aproveitamento da largura disponível. |
| Dashboard | Reorganização dos cartões estatísticos. |
| Gráficos | Apresentação em colunas adequadas à tela. |
| Formulários | Campos adaptados à largura do dispositivo. |
| Botões | Áreas de toque adequadas. |
| Modais | Dimensões e posicionamento adaptados. |
| Tabelas | Rolagem horizontal ou apresentação em cartões, conforme o componente. |
| Paginação | Ajustes para facilitar a navegação. |
| Cabeçalhos | Reorganização de espaçamentos. |

### 4. Configuração do viewport

No arquivo `frontend/index.html`, a configuração de viewport deve permitir que a página utilize a largura real do dispositivo.

Exemplo:

```html
<meta
  name="viewport"
  content="width=device-width, initial-scale=1.0, viewport-fit=cover"
/>
```

### 5. Resultado esperado

Em telas maiores, a interface pode apresentar mais elementos lado a lado, como cartões, gráficos e menus.

Em telas menores, os componentes são reorganizados para facilitar a leitura, a navegação e a interação por toque.

A responsividade não cria uma segunda aplicação. O mesmo frontend atende aos diferentes dispositivos, alterando sua apresentação conforme as dimensões da tela.

---

## 📲 Progressive Web App (PWA)

O Petonline24h possui configuração de **Progressive Web App (PWA)** por meio do `vite-plugin-pwa`.

O projeto utiliza um manifesto próprio e gera um Service Worker durante a compilação de produção.

### 1. Recursos configurados

- Manifesto `manifest.webmanifest`.
- Ícones de 192 × 192 e 512 × 512 pixels.
- Ícone Apple Touch.
- Exibição em modo `standalone`.
- Service Worker gerado pelo `vite-plugin-pwa`.
- Workbox para gerenciamento do pré-cache de recursos estáticos.
- Atualização automática do Service Worker (`registerType: 'autoUpdate'`).
- Navegação com fallback para `index.html`, adequada à aplicação com rotas do React.
- Limpeza de caches antigos do Workbox.

### 2. Arquivos relacionados

| Arquivo | Finalidade |
|---|---|
| `frontend/public/manifest.webmanifest` | Define nome, descrição, rota inicial, cores e ícones do PWA. |
| `frontend/public/icon-192.png` | Ícone de 192 × 192 pixels. |
| `frontend/public/icon-512.png` | Ícone de 512 × 512 pixels. |
| `frontend/public/apple-touch-icon.png` | Ícone para dispositivos Apple. |
| `frontend/vite.config.js` | Configura o `vite-plugin-pwa`, o Workbox e o servidor Vite. |
| `frontend/dist/sw.js` | Service Worker gerado durante o build. |
| `frontend/dist/workbox-*.js` | Arquivo auxiliar gerado pelo Workbox. |
| `frontend/dist/manifest.webmanifest` | Cópia do manifesto incluída na versão de produção. |

Os arquivos dentro de `dist/` são gerados pelo comando `npm run build`. Normalmente, essa pasta não precisa ser versionada no Git, pois pode ser recriada a partir do código-fonte.

### 3. Configuração do Vite

O arquivo `frontend/vite.config.js` registra os plugins React e PWA.

A configuração do PWA utiliza:

- `registerType: 'autoUpdate'` para atualizar automaticamente o Service Worker.
- `injectRegister: 'auto'` para injetar o registro do Service Worker.
- `manifest: false` porque o projeto já mantém o manifesto em `public/manifest.webmanifest`.
- `globPatterns` para definir os tipos de arquivos estáticos incluídos no pré-cache.
- `navigateFallback: 'index.html'` para permitir o fallback das rotas da aplicação.
- `cleanupOutdatedCaches: true` para remover caches antigos.

### 4. Manifesto da aplicação

O arquivo:

```text
frontend/public/manifest.webmanifest
```

contém as informações necessárias para identificar e configurar a aplicação instalável.

Entre as propriedades utilizadas estão:

| Propriedade | Valor / finalidade |
|---|---|
| `name` | Nome completo: `PetOnline 24h`. |
| `short_name` | Nome reduzido: `PetOnline`. |
| `description` | Descrição do sistema. |
| `lang` | `pt-BR`. |
| `start_url` | `/login`. |
| `scope` | `/`. |
| `display` | `standalone`. |
| `background_color` | Cor de fundo da aplicação. |
| `theme_color` | `#0E7C93`. |
| `icons` | Ícones de 192 × 192 e 512 × 512 pixels. |

A rota inicial `/login` direciona a abertura do aplicativo para a tela de login.

O acesso às demais páginas depende da autenticação e das permissões implementadas no sistema.

### 5. Pré-cache e funcionamento offline

O Service Worker e a configuração do Workbox para pré-cache de arquivos estáticos estão implementados.

Isso permite que recursos incluídos no pré-cache possam ser disponibilizados pelo cache após uma visita bem-sucedida e a instalação do Service Worker.

Isso **não significa que todas as funcionalidades funcionem offline**.

Operações que dependem da API FastAPI, do banco MySQL, de autenticação ou de serviços externos continuam exigindo conexão com esses serviços.

O funcionamento offline de fluxos completos, sincronização posterior e tratamento de operações sem conexão não deve ser considerado implementado sem testes específicos.

### 6. Atualização do aplicativo

A configuração `registerType: 'autoUpdate'` permite que o mecanismo do PWA atualize o Service Worker quando uma nova versão estiver disponível.

O Workbox também está configurado para limpar caches antigos.

### 7. Como gerar e verificar a versão de produção

Na pasta `frontend`, execute:

```bash
npm install
npm run build
```

O build deve gerar, entre outros, os seguintes arquivos:

```text
frontend/dist/
├── index.html
├── manifest.webmanifest
├── sw.js
├── workbox-*.js
├── icon-192.png
├── icon-512.png
└── apple-touch-icon.png
```

Para verificar o Service Worker no Windows (CMD), estando dentro da pasta `frontend`:

```cmd
dir dist\sw.js
dir dist\workbox-*.js
dir dist\manifest.webmanifest
```

Para testar a versão compilada localmente:

```bash
npm run preview -- --host 0.0.0.0
```

O Vite Preview normalmente utiliza a porta `4173`. Mantenha o terminal aberto enquanto estiver testando.

### 8. Instalação em dispositivos compatíveis

**Android:**

1. Abra o endereço do sistema em um navegador compatível.
2. Acesse o menu do navegador.
3. Selecione a opção de instalar aplicativo ou adicionar à tela inicial, conforme o navegador.
4. Confirme a instalação.

**iPhone:**

1. Abra o sistema no Safari.
2. Selecione o botão de compartilhamento.
3. Escolha a opção de adicionar à tela de início, quando disponível.
4. Confirme a operação.

**Computadores:**

1. Abra o sistema em um navegador compatível.
2. Utilize a opção de instalação disponibilizada pelo navegador.
3. Confirme a instalação.

### 9. Requisitos para disponibilização em produção

Para disponibilizar o PWA pela internet:

- Hospede o frontend em um endereço acessível.
- Utilize HTTPS. Para instalação e Service Worker, navegadores normalmente exigem um contexto seguro; `localhost` é uma exceção para desenvolvimento.
- Configure corretamente o manifesto e os caminhos dos ícones.
- Gere e publique os arquivos de build, incluindo `sw.js` e o arquivo Workbox.
- Configure a URL de produção da API.
- Autorize a origem do frontend no CORS do backend.
- Teste a instalação, a atualização e os recursos em cache nos navegadores e dispositivos desejados.

O acesso por HTTP em um endereço IP da rede local pode permitir testar a interface, mas não deve ser considerado equivalente a uma publicação HTTPS para instalação PWA.

---

## 🧪 Testes Automatizados

Os testes automatizados do backend utilizam **Pytest**.

Os testes ficam organizados na pasta:

```text
tests/
```

### Categorias de testes

A classificação deve acompanhar os arquivos que realmente existem no repositório.

Os testes que utilizam `TestClient` do FastAPI para chamar endpoints, preparar banco de dados de teste e verificar respostas integram componentes da aplicação e são, em geral, **testes de integração**. Eles não devem ser descritos como testes unitários apenas por utilizarem Pytest.

| Tipo | O que verifica |
|---|---|
| Unitários | Funções, métodos ou regras isoladas, com dependências controladas ou simuladas. |
| Integração | Comunicação entre rotas, serviços, repositórios e banco de dados de teste. |
| Funcionais | Fluxos de uso completos, avaliados a partir do comportamento observado pelo usuário. |

Crie ou mantenha diretórios separados (`tests/unitarios/`, `tests/integracao/` e `tests/funcionais/`) somente quando os respectivos testes estiverem implementados e organizados neles.

### Executar todos os testes

Na raiz do projeto, com o ambiente virtual ativado:

```bash
pytest
```

### Executar com informações detalhadas

```bash
pytest -v
```

### Executar um arquivo específico

```bash
pytest tests/nome_do_arquivo.py -v
```

### Executar os testes de uma pasta

Quando o diretório existir:

```bash
python -m pytest tests/nome_da_categoria -v
```

### Executar com cobertura

Caso o `pytest-cov` esteja instalado:

```bash
pytest --cov=backend --cov-report=term-missing
```

Os testes auxiliam na verificação do comportamento das funcionalidades, das regras de negócio e dos endpoints da aplicação.

**Observação:** testes que utilizam banco de dados de teste devem configurar corretamente suas dependências e não devem modificar o banco de dados real utilizado pela aplicação.

---

## 🧹 Qualidade e Padronização de Código

O projeto utiliza ferramentas de análise estática e formatação para manter o código organizado, padronizado e de fácil manutenção.

### Frontend

O frontend utiliza **ESLint** e **Prettier**.

| Ferramenta | Finalidade |
|---|---|
| ESLint | Identificar problemas e más práticas em JavaScript e React. |
| Prettier | Padronizar automaticamente a formatação dos arquivos. |
| eslint-plugin-react | Aplicar regras específicas para React. |
| eslint-plugin-react-hooks | Verificar boas práticas na utilização dos Hooks. |
| eslint-plugin-unused-imports | Identificar imports não utilizados. |

Comandos executados na pasta `frontend`:

```bash
# Verificar problemas no código
npm run lint

# Corrigir problemas corrigíveis pelo ESLint
npm run lint:fix

# Formatar os arquivos
npm run format

# Verificar a formatação
npm run format:check

# Verificar a compilação do frontend
npm run build

# Auditar vulnerabilidades conhecidas nas dependências
npm audit
```

O resultado da auditoria `npm audit` pode mudar conforme novas vulnerabilidades são identificadas e as dependências são atualizadas. Em uma verificação realizada durante o desenvolvimento, o projeto apresentou zero vulnerabilidades; execute novamente o comando para consultar a situação atual.

### Backend

O backend utiliza **Ruff** para análise estática e formatação do código Python.

Comandos executados na raiz do projeto:

```bash
# Verificar problemas no código
python -m ruff check backend tests

# Corrigir problemas automaticamente
python -m ruff check backend tests --fix

# Formatar o código
python -m ruff format backend tests

# Verificar a formatação
python -m ruff format --check backend tests
```

Essas ferramentas auxiliam na manutenção da consistência do código e na identificação antecipada de problemas.

---

## 🛠️ Solução de Problemas

### 1. Erro ao conectar com o MySQL

Verifique:

- Se o servidor MySQL está em execução.
- Se o banco de dados foi criado.
- Se as credenciais estão corretas.
- Se a porta configurada está correta.
- Se a URL de conexão utilizada pelo SQLAlchemy corresponde ao arquivo `.env`.

### 2. Erro ao iniciar o Uvicorn

Confira se o ambiente virtual está ativado e se as dependências foram instaladas:

```bash
pip install -r requirements.txt
```

Verifique também se o comando está sendo executado na raiz correta do projeto:

```bash
uvicorn main:app --reload
```

### 3. Erro de comunicação entre frontend e backend

Verifique:

- Se o backend está em execução.
- Se a API está acessível.
- Se a URL configurada no Axios está correta.
- Se o CORS permite a origem utilizada pelo frontend.
- Se o token JWT está sendo enviado corretamente nas rotas protegidas.

### 4. Frontend não inicia

Entre na pasta `frontend` e execute:

```bash
npm install
npm run dev
```

Caso necessário, confira as mensagens de erro apresentadas pelo Vite.

### 5. Celular não consegue acessar o sistema

Confira:

- Se o computador e o celular conseguem se comunicar pela rede local.
- Se o endereço IPv4 utilizado está correto.
- Se o frontend foi iniciado com `--host 0.0.0.0`.
- Se o backend está aceitando conexões externas.
- Se o firewall permite as conexões.
- Se o CORS autoriza a origem do frontend.
- Se a rede institucional não possui isolamento entre dispositivos.

**Observação:** o computador pode estar conectado por cabo Ethernet e o celular por Wi-Fi. Isso não impede o acesso por si só. O importante é que a rede permita a comunicação entre os dispositivos.

### 6. PWA não apresenta a opção de instalação

Confira:

- Se o manifesto está acessível.
- Se os ícones existem e possuem os caminhos corretos.
- Se o arquivo `sw.js` foi gerado.
- Se o Service Worker está sendo servido corretamente.
- Se a versão de produção foi compilada.
- Se o sistema está sendo acessado em um contexto seguro, normalmente HTTPS ou localhost.
- Se o navegador oferece suporte aos requisitos de instalação.

### 7. O link de recuperação de senha não chega

Confira:

- **Terminal do backend:** sem `SMTP_HOST` no `.env`, nenhum e-mail é enviado. No ambiente de desenvolvimento, o link pode aparecer no terminal.
- **Erro de envio:** se aparecer uma falha ao enviar o e-mail de redefinição de senha, confira a mensagem apresentada no terminal.
- **Erro de autenticação SMTP:** no Gmail, utilize uma senha de app em `SMTP_PASSWORD`, e não a senha normal da conta.
- **Erro de conexão:** verifique a porta SMTP e se a rede permite a comunicação com o servidor.
- **Pedidos seguidos:** há um intervalo entre solicitações. Aguarde antes de solicitar novamente.
- **E-mail não cadastrado:** a tela pode responder da mesma maneira por segurança, sem revelar se existe uma conta.
- **Caixa de spam:** verifique a pasta de spam.
- **Erro ao solicitar o link:** confira se as migrações foram aplicadas.

### 8. Vite: "Failed to resolve import"

O arquivo indicado no erro não existe no caminho esperado.

Confira:

- O nome do arquivo.
- As letras maiúsculas e minúsculas.
- A pasta onde o arquivo está localizado.
- Se o caminho do import está correto.

### 9. Erros ao executar `alembic upgrade head`

Comece sempre por:

```bash
alembic current
alembic heads
```

- **`Table '...' already exists`:** verifique se a tabela já existe e se o histórico do Alembic corresponde à estrutura atual do banco.
- **`Can't locate revision`:** confira se os arquivos de migração estão presentes em `alembic/versions/`.
- **`Multiple head revisions are present`:** verifique as migrações e avalie a criação de uma migração de junção.
- **`Access denied` ou `Can't connect to MySQL`:** confira o `.env` e se o MySQL está em execução.
- **`Unknown database 'veterinaria'`:** crie o banco antes de executar as migrações.

---

## 📅 Cronograma do Projeto

O desenvolvimento foi organizado em quatro etapas, distribuídas ao longo dos bimestres.

### 1º Bimestre — Planejamento e Estruturação

**Período:** 12/03/2026 a 18/05/2026

Etapa destinada ao planejamento, levantamento de requisitos e organização inicial do projeto.

#### 12/03/2026 a 10/04/2026 — Planejamento e Documentação

- Definição do objetivo do sistema.
- Levantamento dos requisitos funcionais.
- Escolha das tecnologias.
- Criação do repositório no GitHub.
- Elaboração e atualização da documentação.

#### 11/04/2026 a 18/05/2026 — Prototipação e Estrutura Inicial

- Desenvolvimento dos protótipos utilizando Canva.
- Planejamento das telas.
- Definição dos fluxos de navegação.
- Configuração do ambiente de desenvolvimento.
- Estruturação inicial da API REST.

### 2º Bimestre — Desenvolvimento dos Módulos Principais

**Período:** 19/05/2026 a 20/07/2026

Etapa destinada ao desenvolvimento das funcionalidades principais do backend.

#### 19/05/2026 a 20/06/2026 — Backend

- Cadastro de usuários.
- Login e logout.
- Cadastro de clientes.
- Cadastro de animais.
- Implementação da autenticação JWT.
- Implementação das regras de negócio.
- Testes dos endpoints.

#### 21/06/2026 a 20/07/2026 — Consultas e Serviços

- Agendamento de consultas.
- Agendamento de serviços.
- Registro de atendimentos.
- Histórico de consultas e serviços.
- Configuração do banco de dados.
- Correção de erros encontrados.

### 3º Bimestre — Frontend e Módulo Pet Shop

**Período:** 10/08/2026 a 13/10/2026

Etapa destinada ao desenvolvimento das interfaces e funcionalidades de gerenciamento e venda de produtos.

#### 10/08/2026 a 10/09/2026 — Desenvolvimento do Frontend

- Página inicial.
- Tela de login e cadastro.
- Telas de clientes, animais e agendamentos.
- Integração entre frontend e backend.

#### 11/09/2026 a 13/10/2026 — Módulo Pet Shop

- Cadastro de produtos.
- Busca e listagem de produtos.
- Implementação do carrinho de compras.
- Integração das funcionalidades de compra.
- Ajustes visuais.
- Responsividade.

### 4º Bimestre — Infraestrutura e Entrega Final

**Período:** 14/10/2026 a 18/12/2026

Etapa destinada à infraestrutura, aos testes e à preparação da entrega final.

#### 14/10/2026 a 15/11/2026 — Infraestrutura

- Planejamento da containerização com Docker.
- Configuração dos containers.
- Planejamento dos arquivos YAML.
- Preparação da implantação com Kubernetes.
- Testes de infraestrutura.

#### 16/11/2026 a 18/12/2026 — Finalização

- Testes finais do sistema.
- Correção de bugs.
- Atualização da documentação.
- Organização do repositório.
- Criação dos slides.
- Preparação da apresentação.
- Entrega final do projeto.

**Observação:** as atividades de infraestrutura e implantação devem ser consideradas concluídas somente após sua implementação e validação no projeto.

---

## 📌 Considerações Finais

O **Petonline24h** foi desenvolvido para oferecer uma solução integrada ao gerenciamento de uma clínica veterinária e de um pet shop, reunindo funcionalidades administrativas, veterinárias e comerciais em uma única aplicação.

A utilização de React, FastAPI e MySQL permite separar a interface, o processamento das regras de negócio e o armazenamento das informações, favorecendo a organização e a manutenção do sistema.

A integração entre frontend e backend permite que as operações sejam realizadas por meio de uma API REST, enquanto a autenticação JWT, a recuperação de senha por e-mail e o controle de permissões organizam o acesso às funcionalidades conforme o perfil do usuário.

As configurações de rede local possibilitam acessar o sistema por computadores, celulares e tablets conectados à mesma rede. A responsividade adapta a interface às dimensões dos dispositivos, proporcionando uma navegação mais adequada em telas menores.

Além disso, a configuração PWA permite instalar o Petonline24h em dispositivos compatíveis, oferecendo uma experiência semelhante à de um aplicativo, com ícone próprio, abertura independente do navegador e pré-cache de recursos estáticos pelo Service Worker. As operações que dependem da API e do banco de dados continuam exigindo conectividade.

Dessa forma, o projeto reúne conhecimentos de desenvolvimento frontend, backend, banco de dados, autenticação, arquitetura de software, responsividade, integração de sistemas e tecnologias web modernas.

---

**Projeto acadêmico desenvolvido para a disciplina POAS.**