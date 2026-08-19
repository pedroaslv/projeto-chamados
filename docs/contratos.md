# Contrato inicial — API de Chamados

## Recurso
- Nome: `chamados`
- Finalidade: registrar e acompanhar chamados de suporte abertos por Clientes e atendidos por Atendentes.

## Formato de dados
- Requisições e respostas: JSON

## Atributos

| Campo | Tipo | Obrigatório na criação? | Descrição | Exemplo |
|---|---|---|---|---|
| id | número inteiro | Não | Identificador do chamado | 42 |
| descricao | texto | Sim | Detalhamento do problema | "Não consigo acessar a tela de consultas." |
| assunto | texto | Sim | Assunto vinculado ao chamado | "Acesso ao sistema" |
| status | texto | Não | Situação do chamado. Definido pelo servidor; valores aceitos: `aberto`, `em_atendimento`, `resolvido` | "aberto" |
| cliente | texto | Sim | Identificação do Cliente que abriu o chamado | "financeiro@retrodev.com.br" |
| atendente | texto | Não | Identificação do Atendente responsável. Preenchido quando alguém assume o chamado | null |
| dataAbertura | data/hora | Não | Preenchida pelo servidor na criação | "2026-08-18T10:00:00Z" |
| dataResolucao | data/hora | Não | Preenchida pelo servidor ao resolver o chamado | null |

## Endpoints

| Método | URI | Finalidade | Parâmetros | Status previstos |
|---|---|---|---|---|
| GET | /chamados | Lista chamados | Opcional: `status` | 200 |
| GET | /chamados/{id} | Consulta um chamado | id na URI | 200, 404 |
| POST | /chamados | Cria um chamado | Corpo JSON | 201, 400 |
| PATCH | /chamados/{id} | Atualiza parcialmente um chamado | id na URI, corpo JSON | 200, 400, 404 |
| DELETE | /chamados/{id} | Remove um chamado | id na URI | 204, 404 |
| GET | /chamados/{id}/mensagens | Lista as mensagens do chamado | id na URI | 200, 404 |
| POST | /chamados/{id}/mensagens | Publica uma mensagem no chamado | id na URI, corpo JSON | 201, 400, 404 |

### Sub-recurso: mensagens


| Campo | Tipo | Obrigatório na criação? | Descrição | Exemplo |
|---|---|---|---|---|
| id | número inteiro | Não | Identificador da mensagem | 7 |
| autor | texto | Sim | Quem enviou: `cliente` ou `atendente` | "atendente" |
| conteudo | texto | Sim | Texto da mensagem | "Poderia habilitar o acesso remoto para verificação?" |
| dataEnvio | data/hora | Não | Preenchida pelo servidor no envio | "2026-08-18T14:32:00Z" |

## Exemplos

### Criação bem-sucedida

```
POST /chamados
Content-Type: application/json

{
  "descricao": "Não consigo acessar a tela de consultas.",
  "assunto": "Acesso ao sistema",
  "cliente": "financeiro@retrodev.com.br"
}
```

```
HTTP/1.1 201 Created
Content-Type: application/json
Location: /chamados/42

{
  "id": 42,
  "descricao": "Não consigo acessar a tela de consultas.",
  "assunto": "Acesso ao sistema",
  "status": "aberto",
  "cliente": "financeiro@retrodev.com.br",
  "atendente": null,
  "dataAbertura": "2026-08-18T10:00:00Z",
  "dataResolucao": null
}
```

### Erro 400 — dado inválido (criação sem `assunto`)

```
POST /chamados
Content-Type: application/json

{
  "descricao": "Não consigo acessar a tela de consultas.",
  "cliente": "financeiro@retrodev.com.br"
}
```

```
HTTP/1.1 400 Bad Request
Content-Type: application/json

{
  "erro": "Dado inválido",
  "detalhes": [
    { "campo": "assunto", "mensagem": "O assunto é obrigatório." }
  ]
}
```

### Erro 404 — recurso inexistente

```
GET /chamados/9999
```

```
HTTP/1.1 404 Not Found
Content-Type: application/json

{
  "erro": "Chamado não encontrado",
  "detalhes": [
    { "campo": "id", "mensagem": "Não existe chamado com o id informado." }
  ]
}
```

### Publicação de mensagem em um chamado

```
POST /chamados/57/mensagens
Content-Type: application/json

{
  "autor": "atendente",
  "conteudo": "Poderia habilitar o acesso remoto para verificação?"
}
```

```
HTTP/1.1 201 Created
Content-Type: application/json
Location: /chamados/57/mensagens/12

{
  "id": 12,
  "autor": "atendente",
  "conteudo": "Poderia habilitar o acesso remoto para verificação?",
  "dataEnvio": "2026-08-18T14:32:00Z"
}
```

### Erro 400 — mensagem em chamado já resolvido

```
POST /chamados/57/mensagens
Content-Type: application/json

{
  "autor": "cliente",
  "conteudo": "Ainda preciso de ajuda com isso."
}
```

```
HTTP/1.1 400 Bad Request
Content-Type: application/json

{
  "erro": "Operação inválida",
  "detalhes": [
    { "campo": "status", "mensagem": "Não é possível enviar mensagens em um chamado resolvido." }
  ]
}
```

## Decisões e dúvidas pendentes

Decisões
- Cada chamado tem apenas 1 assunto e, no máximo, 1 atendente vinculado.
- Chamado com status `resolvido` não pode ser reaberto; a API não deve aceitar `PATCH` que volte o status para `aberto` ou `em_atendimento` depois de `resolvido`.
- Atribuição de atendente é livre: o `PATCH` é o meio pelo qual um Atendente assume um chamado (preenchendo `atendente` e mudando `status` para `em_atendimento`).
- Mensagens são um sub-recurso de `chamados` (`/chamados/{id}/mensagens`), não um recurso independente, pois só existem vinculadas a um chamado já aberto.
- Chamados com status `resolvido` não aceitam novas mensagens.

Dúvidas pendentes:
- O `PATCH /chamados/{id}` deve permitir alterar `descricao` e `assunto` depois de criado, ou apenas `status`/`atendente`?
- Como identificar `cliente` e `atendente` no corpo da requisição (e-mail, id numérico) — depende da definição do cadastro de usuários (ver dúvida no planejamento, item 9).
- Uma mensagem enviada logo após a abertura (status `aberto`, antes de um Atendente assumir) deve ser permitida, ou só a partir de `em_atendimento`?
