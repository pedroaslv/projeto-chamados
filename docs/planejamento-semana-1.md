# System of a Call

## 1. Problema e domínio
Atualmente, a empresa contratante não possui um canal oficial e centralizado de comunicação com seus clientes. Dessa forma, os atendimentos são iniciados por diferentes meios, como telefone, aplicativos de mensagens e e-mail, o que pode causar dificuldades na organização e no controle dos chamados.

Além disso, os chamados são registrados em planilhas, dificultando o atendimento simultâneo por mais de um atendente, bem como o acompanhamento do andamento, a organização das informações e a finalização dos atendimentos.

O sistema terá como objetivo centralizar os chamados de suporte e os atendimentos aos clientes em uma única aplicação web, facilitando o registro, a organização e o acompanhamento de cada solicitação.

##### Domínio: Gestão de chamados de suporte.

## 2. Escopo Inicial
A primeira versão permitirá:

- Abertura de novos chamados
- Comunicação entre cliente e atendente, dentro de cada Chamado
- Acompanhamento de chamados
- Mudança de Status do chamado
- Resolver chamados
- Configuração Prévia dos Assuntos

## 3. Evolução Futura
- Dashboard na Tela Inicial
- Relatórios de Chamados, tempo de atendimento
- Satisfação e avaliação do Cliente para cada chamado
- Notificação de novos chamados
- Envio de Anexos

## 4. Pessoas Usuárias
| Pessoa Usuária | Objetivo principal |
|---|---|
|Cliente|Abrir e acompanhar chamados, Comunicar com o atendente de seu chamado|
|Atendente|Receber, atualizar e finalizar chamados, comunicar com o Cliente do chamado atendimento|
|Administrador|Configurar o sistema (assuntos, atendentes e demais parâmetros) e gerenciar o funcionamento geral do atendimento|

## 5. Requisitos Funcionais

| Código | Requisito |
|---|---|
|RF01|O sistema deve permitir que o Cliente abra um novo chamado|
|RF02|O sistema deve permitir que o Cliente acompanhe o andamento e o status de seus chamados|
|RF03|O sistema deve permitir a troca de mensagens entre Cliente e Atendente dentro de cada chamado|
|RF04|O sistema deve permitir que o Atendente visualize a fila de chamados abertos e escolha livremente qual atender|
|RF05|O sistema deve permitir que o Atendente atualize o status do chamado (ex.: aberto, em atendimento, resolvido)|
|RF06|O sistema deve permitir que o Atendente finalize (resolva) um chamado|
|RF07|O sistema deve manter o histórico de mensagens e alterações de status de cada chamado|
|RF08|O sistema deve permitir que o Administrador cadastre, edite e remova os assuntos disponíveis para abertura de chamados|
|RF09|O sistema deve permitir que o Administrador gerencie os usuários do sistema (Clientes e Atendentes)|
|RF10|O sistema deve permitir que o Administrador configure os parâmetros gerais do sistema|
|RF11|O sistema deve permitir que o Cliente se cadastre e realize login com senha|
|RF12|O sistema não deve permitir a reabertura de um chamado resolvido, exigindo a criação de um novo chamado|

## 6. Recursos do Sistema

|Recurso | Informações|
|---|---|
|Usuário|id, nome, e-mail, senha, perfil (Cliente, Atendente ou Administrador)|
|Chamado|id, assunto, descrição, status, cliente, atendente, data de abertura, data de resolução|
|Assunto|id, nome, descrição, ativo|
|Mensagem|id, chamado, autor, conteúdo, data de envio|

## 7. Fluxo Prioritário

1. Cliente seleciona um assunto e abre um novo chamado
2. Chamado é registrado com status "aberto"
3. Atendente recebe o chamado
4. Atendente atualiza o status pertinente
5. Cliente e Atendente trocam mensagens dentro do chamado, se necessário
6. Atendente resolve o chamado, atualizando o status para "resolvido"

## 8. Decisões da Equipe
- Atribuição de chamados: o Atendente escolhe livremente o chamado que deseja atender
- Cada chamado terá apenas 1 Atendente vinculado por vez
- Chamado resolvido não pode ser reaberto; o Cliente deve abrir um novo chamado
- Cliente terá cadastro e login completos (com senha)
- Cada chamado terá apenas 1 Assunto vinculado

## 9. Dúvidas em Aberto
- Permitir que o Administrador possa criar diferentes tipos de Status? Ou entregar com Status prontos e imutáveis?
- Atendentes e Administradores também terão cadastro com senha própria, ou serão criados apenas pelo Administrador?
