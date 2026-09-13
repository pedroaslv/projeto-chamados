# Evidência de testes — Atividade 3 (API de Chamados)

## Testes automatizados

```
cd backend
python -m pytest -q
```

Resultado:

```
.....                                                                    [100%]
5 passed
```

Casos cobertos em `backend/tests/test_chamados.py`:
- consulta retorna lista (200 OK)
- cadastro válido retorna 201 Created e o item aparece na listagem
- título ausente retorna 400 com erro padronizado
- descrição ausente retorna 400 com erro padronizado
- prioridade inválida retorna 400 com erro padronizado

## Testes manuais (curl)

Com o servidor rodando (`uvicorn app.main:app --reload` dentro de `backend/`):

### GET /chamados (lista vazia)
```
GET /chamados
```
```
200 OK
[]
```

### POST /chamados (cadastro válido)
```
POST /chamados
Content-Type: application/json

{
  "titulo": "Não consigo acessar o sistema",
  "descricao": "A tela de autenticação informa que minhas credenciais são inválidas.",
  "prioridade": "alta"
}
```
```
201 Created
{
  "id": "1",
  "titulo": "Não consigo acessar o sistema",
  "descricao": "A tela de autenticação informa que minhas credenciais são inválidas.",
  "prioridade": "alta"
}
```

### GET /chamados (após o cadastro)
```
200 OK
[
  {
    "id": "1",
    "titulo": "Não consigo acessar o sistema",
    "descricao": "A tela de autenticação informa que minhas credenciais são inválidas.",
    "prioridade": "alta"
  }
]
```

### POST /chamados (título ausente)
```
POST /chamados
Content-Type: application/json

{
  "descricao": "desc",
  "prioridade": "baixa"
}
```
```
400 Bad Request
{
  "erro": "DADOS_INVALIDOS",
  "mensagem": "Não foi possível cadastrar o chamado.",
  "campos": { "titulo": "Este campo é obrigatório." }
}
```

### POST /chamados (prioridade inválida)
```
POST /chamados
Content-Type: application/json

{
  "titulo": "t",
  "descricao": "d",
  "prioridade": "urgente"
}
```
```
400 Bad Request
{
  "erro": "DADOS_INVALIDOS",
  "mensagem": "Não foi possível cadastrar o chamado.",
  "campos": { "prioridade": "Use baixa, media ou alta." }
}
```
