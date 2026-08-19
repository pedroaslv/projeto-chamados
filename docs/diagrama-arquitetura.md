# Diagrama de Arquitetura — System of a Call

## Diagrama

```mermaid
flowchart TD
    Usuario["Pessoa Usuária<br/>(Cliente / Atendente / Administrador)"]
    Frontend["Interface Web<br/>(Front-end)"]
    API["API"]
    Backend["Back-end<br/>(Regras de Negócio)"]
    DB[("Banco de Dados")]
    Notif["Serviço de Notificações<br/>(futuro)"]

    Usuario --> Frontend
    Frontend --> API
    API --> Backend
    Backend --> DB

    Backend -.-> Notif

    style Notif stroke-dasharray: 5 5
```

> O bloco **Serviço de Notificações** é uma evolução futura (ver item 3 do [planejamento-semana-1.md](planejamento-semana-1.md)) e não faz parte do escopo obrigatório da primeira versão. Por isso está ligado com linha pontilhada, indicando que se conecta ao Back-end e não ao fluxo principal.

## Discussão

**O que a interface faz neste fluxo?**
Apresenta as telas para Cliente, Atendente e Administrador (abertura de chamado, troca de mensagens, fila de chamados, configurações), captura as ações da pessoa usuária e envia as requisições para a API. Não guarda regra de negócio nem acessa o banco diretamente.

**Qual regra precisa ficar no back-end?**
As regras definidas nos Requisitos Funcionais e nas Decisões da Equipe: quem pode abrir/assumir um chamado, transições de status válidas, impedir que um chamado resolvido seja reaberto (RF12), vincular apenas 1 Atendente e 1 Assunto por chamado, e as permissões de cada perfil (Cliente, Atendente, Administrador).

**Onde os chamados são armazenados?**
No Banco de Dados, na entidade `Chamado` (junto com `Usuário`, `Assunto` e `Mensagem`), conforme o item 6 do planejamento. O back-end é o único componente com acesso direto ao banco.

**Qual componente pode ser substituído com menor impacto se as responsabilidades estiverem separadas?**
A Interface Web: por consumir a API por contrato (sem regra de negócio embutida), pode ser trocada (ex.: por um app mobile) sem exigir mudanças no back-end ou no banco de dados.
