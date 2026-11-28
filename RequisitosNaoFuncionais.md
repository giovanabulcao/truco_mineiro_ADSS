# Truco Mineiro em Duplas — Requisitos Não Funcionais

Os requisitos não funcionais abaixo foram definidos de forma compatível com o protótipo local. Metas numéricas devem ser verificadas em ambiente de execução definido antes de serem tratadas como resultados medidos.

## RNF-01 — Compatibilidade

**Categoria:** Compatibilidade.

**Requisito:** A aplicação deve funcionar em navegadores modernos com suporte a HTML, CSS e JavaScript atuais, sem exigir instalação de bibliotecas para jogar.

**Verificação:** Teste de execução nos navegadores escolhidos para a entrega.

## RNF-02 — Facilidade de execução

**Categoria:** Usabilidade.

**Requisito:** O jogador deve conseguir iniciar o jogo abrindo o arquivo `Truco_Mineiro.html`, sem configurar servidor ou banco de dados.

**Verificação:** Inspeção e teste de uso.

## RNF-03 — Clareza da interface

**Categoria:** Usabilidade.

**Requisito:** A interface deve apresentar os nomes, o placar, o valor da mão, as cartas do jogador e as ações disponíveis de forma identificável.

**Verificação:** Inspeção da interface.

## RNF-04 — Feedback de ações

**Categoria:** Usabilidade.

**Requisito:** Ações inválidas ou indisponíveis devem apresentar mensagens que expliquem por que não podem ser executadas.

**Verificação:** Testes de ações inválidas.

## RNF-05 — Consistência das regras

**Categoria:** Confiabilidade.

**Requisito:** O resultado das comparações e da pontuação deve seguir as regras de negócio documentadas e a configuração selecionada.

**Verificação:** Testes automatizados do motor de regras.

## RNF-06 — Integridade das cartas

**Categoria:** Confiabilidade.

**Requisito:** Uma carta não pode pertencer simultaneamente a mais de uma mão ou posição de jogo na mesma mão.

**Verificação:** Testes automatizados e simulação de partidas.

## RNF-07 — Privacidade das cartas

**Categoria:** Segurança/privacidade local.

**Requisito:** A interface deve ocultar as cartas dos bots e não revelar o valor de uma carta jogada coberta.

**Verificação:** Inspeção da interface durante a partida.

## RNF-08 — Organização e manutenção

**Categoria:** Manutenibilidade.

**Requisito:** O código deve permanecer sem dependências externas em tempo de execução, com o motor de regras identificado e separado visualmente da parte de interface dentro do arquivo HTML.

**Verificação:** Inspeção do código-fonte.

## RNF-09 — Redução de movimento

**Categoria:** Acessibilidade.

**Requisito:** A interface deve respeitar a preferência do navegador por movimento reduzido, desativando animações quando `prefers-reduced-motion` estiver ativo.

**Verificação:** Inspeção e teste da configuração de acessibilidade do sistema.

## RNF-10 — Limites do protótipo

**Categoria:** Confiabilidade/escopo.

**Requisito:** A aplicação deve informar claramente que a pausa/reconexão é simulada localmente e que não há persistência de dados nem partida em rede.

**Verificação:** Inspeção da documentação e da apresentação do projeto.
