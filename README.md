<p align="center">
  <img src="docs/assets/logo.png" alt="System of a Call" width="180">
</p>

# System of a Call

Sistema web para registrar, acompanhar e gerenciar chamados de suporte, centralizando em um único lugar o que hoje é feito por telefone, mensagens, e-mail e planilhas.

## Documentação

- [Planejamento inicial](docs/planejamento-semana-1.md) - problema, escopo, requisitos funcionais, recursos e fluxo prioritário
- [Diagrama de arquitetura](docs/diagrama-arquitetura.md) - visão geral dos componentes do sistema
- [Contrato da API de chamados](docs/contratos.md) - endpoints, atributos e exemplos de requisição/resposta
- [Evidência de testes da Atividade 3](docs/evidencia-testes-atividade-3.md) - execução dos testes automatizados e manuais
- [Evidência de testes da Atividade 4](docs/evidencia-testes-atividade-4.md) - persistência em SQLite e testes de sucesso/erro

## Back-end (API de Chamados)

API do recurso `chamado`, em Python com FastAPI. Os dados são persistidos em um banco **SQLite local** (arquivo `backend/chamados.db`, gerado automaticamente e não versionado).

### Modelo do recurso

```
Chamado
- id: identificador único (gerado pelo banco)
- titulo: texto obrigatório
- descricao: texto obrigatório
- prioridade: baixa | media | alta
- status: aberto | em_andamento | fechado (padrão: aberto)
- criado_em: data e hora (gerada pelo banco)
```

### Script de criação do banco

O script `database/001_criar_tabela_chamados.sql` cria a tabela `chamados`. Ele é executado automaticamente pela aplicação ao iniciar (não é necessário rodar manualmente), mas também pode ser aplicado à mão em um cliente SQLite, se necessário:

```bash
sqlite3 backend/chamados.db < database/001_criar_tabela_chamados.sql
```

### Variáveis de ambiente

Nenhuma. O caminho do arquivo do banco (`backend/chamados.db`) é fixo no código, por se tratar de SQLite local sem credenciais.

### Como rodar

```bash
cd backend
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate # Linux/macOS
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Se a ativação do ambiente virtual for bloqueada pela política de execução do PowerShell, execute antes:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

A API sobe em `http://127.0.0.1:8000`. Documentação interativa automática em `http://127.0.0.1:8000/docs`.

### Endpoints

- `GET /chamados` — lista os chamados persistidos
- `GET /chamados/{id}` — consulta um chamado pelo id (404 se não existir)
- `POST /chamados` — cadastra um chamado (`titulo`, `descricao`, `prioridade`)

### Como testar

```bash
cd backend
python -m pytest -q
```

Os testes usam um arquivo SQLite separado (`chamados_teste.db`) para não misturar com os dados de uso manual.