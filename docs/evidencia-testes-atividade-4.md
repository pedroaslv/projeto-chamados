# Evidência de testes — Atividade 4 (Persistência em SQLite)

## Decisão técnica

Optamos por **SQLite** como banco relacional local: não exige instalar/configurar um servidor separado, o driver (`sqlite3`) já vem na biblioteca padrão do Python, e o arquivo do banco fica isolado em `backend/chamados.db` (ignorado pelo Git). O acesso a dados foi isolado em `backend/app/db.py` e `backend/app/services/chamado_service.py`, para que o controlador (`backend/app/routers/chamados.py`) não tenha SQL nem regra de negócio — só recebe a requisição e delega ao serviço.

## Testes automatizados

```
cd backend
python -m pytest -q
```

Resultado:

```
.......                                                                  [100%]
7 passed
```

Casos cobertos em `backend/tests/test_chamados.py` (usando um arquivo SQLite de teste próprio, `chamados_teste.db`):
- consulta retorna lista (200 OK)
- cadastro válido retorna 201 Created, com `status` padrão `aberto` e `criado_em` preenchido, e o item aparece na listagem
- consulta por id retorna o chamado recém-criado (200 OK)
- consulta por id inexistente retorna 404 com erro padronizado
- título ausente retorna 400 com erro padronizado
- descrição ausente retorna 400 com erro padronizado
- prioridade inválida retorna 400 com erro padronizado

## Testes manuais (curl) — demonstrando persistência real

Servidor iniciado com `uvicorn app.main:app --port 8001` (arquivo `chamados.db` recém-criado).

### 1. Cadastro válido
```
POST /chamados
Content-Type: application/json

{
  "titulo": "Acesso bloqueado",
  "descricao": "Não consigo acessar o painel de atendimento.",
  "prioridade": "alta"
}
```
```
201 Created
{
  "id": 1,
  "titulo": "Acesso bloqueado",
  "descricao": "Não consigo acessar o painel de atendimento.",
  "prioridade": "alta",
  "status": "aberto",
  "criado_em": "2026-09-13 14:05:20"
}
```

### 2. Consulta da lista
```
GET /chamados
```
```
200 OK
[
  {
    "id": 1,
    "titulo": "Acesso bloqueado",
    "descricao": "Não consigo acessar o painel de atendimento.",
    "prioridade": "alta",
    "status": "aberto",
    "criado_em": "2026-09-13 14:05:20"
  }
]
```

### 3. Consulta por id
```
GET /chamados/1
```
```
200 OK
{ "id": 1, "titulo": "Acesso bloqueado", ... }
```

### 4. Consulta de id inexistente
```
GET /chamados/999
```
```
404 Not Found
{
  "erro": "CHAMADO_NAO_ENCONTRADO",
  "mensagem": "Não existe chamado com o id informado."
}
```

### 5. Cadastro inválido (sem título)
```
POST /chamados
Content-Type: application/json

{ "descricao": "d", "prioridade": "baixa" }
```
```
400 Bad Request
{
  "erro": "DADOS_INVALIDOS",
  "mensagem": "Não foi possível cadastrar o chamado.",
  "campos": { "titulo": "Este campo é obrigatório." }
}
```

### 6. Confirmação direta na tabela do banco
```
python -c "import sqlite3; c = sqlite3.connect('chamados.db'); print(list(c.execute('SELECT * FROM chamados')))"
```
```
[(1, 'Acesso bloqueado', 'Não consigo acessar o painel de atendimento.', 'alta', 'aberto', '2026-09-13 14:05:20')]
```

### 7. Persistência após reiniciar o servidor

O processo do `uvicorn` foi encerrado e reiniciado. Uma nova consulta a `GET /chamados` retornou o mesmo chamado criado antes do reinício, confirmando que os dados sobrevivem ao restart do serviço (diferente da versão em memória da Atividade 3).
