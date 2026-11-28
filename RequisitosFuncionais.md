# Truco Mineiro em Duplas — Requisitos Funcionais

Os requisitos abaixo descrevem o protótipo local entregue. Quando uma função é apenas simulada, isso está indicado no próprio requisito.

## RF-01 — Configurar participantes e duplas

O sistema deve permitir informar quatro nomes e selecionar a dupla de cada participante. Deve rejeitar nomes vazios, nomes repetidos e configurações que não resultem em duas duplas com dois participantes cada.

**Casos de uso:** UC-001, UC-002.

## RF-02 — Configurar variantes da partida

O sistema deve permitir selecionar o perfil de pontuação Dobrada ou Clássica e definir se o truco vale pela rodada atual ou pela mão inteira. A configuração deve ser aplicada durante toda a partida.

**Casos de uso:** UC-024.

## RF-03 — Iniciar partida e controlar placar

O sistema deve iniciar o placar em zero, sortear o distribuidor inicial, controlar a sequência de mãos e encerrar a partida quando uma dupla alcançar 12 pontos.

**Casos de uso:** UC-001, UC-012, UC-014, UC-019.

## RF-04 — Preparar e distribuir cartas

O sistema deve criar e embaralhar um baralho de 40 cartas, distribuir três cartas para cada participante e impedir que uma carta seja distribuída mais de uma vez na mesma mão.

**Casos de uso:** UC-003, UC-015.

## RF-05 — Aplicar a hierarquia das cartas

O sistema deve comparar as cartas conforme a ordem das manilhas fixas do Truco Mineiro e a hierarquia das cartas comuns, sem utilizar Vira.

**Casos de uso:** UC-010.

## RF-06 — Controlar a vez e registrar jogadas

O sistema deve indicar a vez, aceitar a escolha de uma carta pelo jogador quando for sua vez, remover a carta da mão e atualizar a mesa. Não deve permitir reutilizar cartas já jogadas.

**Casos de uso:** UC-005.

## RF-07 — Permitir carta coberta

O sistema deve permitir marcar uma carta como coberta somente nas situações previstas pelas regras do jogo e considerar seu valor como zero na comparação da rodada.

**Casos de uso:** UC-016.

## RF-08 — Determinar o resultado da rodada e da mão

O sistema deve comparar as quatro jogadas, identificar vitória ou empate da rodada e aplicar a sequência de resultados para determinar a dupla vencedora da mão.

**Casos de uso:** UC-010, UC-011.

## RF-09 — Solicitar e responder a aumentos

O sistema deve permitir solicitar o próximo aumento permitido e apresentar a decisão à dupla adversária. A resposta pode ser aceitar, aumentar novamente quando permitido ou correr.

**Casos de uso:** UC-006, UC-007, UC-008, UC-009.

## RF-10 — Aplicar pontuação dos pedidos

O sistema deve atualizar o valor da mão conforme o perfil escolhido, atribuir os pontos correspondentes ao resultado e impedir que o placar ultrapasse 12.

**Casos de uso:** UC-012.

## RF-11 — Tratar mãos especiais

O sistema deve identificar Mão de Dez/Onze e Mão de Ferro conforme o perfil e o placar, aplicar suas regras específicas e bloquear pedidos de truco nessas situações.

**Casos de uso:** UC-017, UC-018.

## RF-12 — Controlar os participantes automatizados

O sistema deve executar as ações dos três participantes controlados por bots, incluindo decisões de jogo e respostas às solicitações de aumento.

**Casos de uso:** UC-003, UC-005.

## RF-13 — Exibir placar e valor da mão

O sistema deve manter visíveis o placar das duas duplas e o valor atual da mão durante a partida.

**Casos de uso:** UC-013.

## RF-14 — Exibir ajuda contextual

O sistema deve disponibilizar uma área de consulta com informações sobre as regras aplicáveis à situação atual da partida.

**Casos de uso:** UC-022.

## RF-15 — Registrar e consultar histórico

O sistema deve registrar as principais ações da partida e permitir a consulta do histórico durante a execução.

**Casos de uso:** UC-023.

## RF-16 — Apresentar sinais predefinidos

O sistema deve disponibilizar sinais visuais predefinidos para seleção pelo jogador, exceto durante a Mão de Ferro.

**Casos de uso:** UC-020.

## RF-17 — Simular pausa e retomada

O sistema deve permitir pausar a execução por meio da opção de simulação de queda e retomar a partida pela opção de reconexão na mesma página. Esse requisito não representa comunicação real em rede.

**Casos de uso:** UC-021.

## RF-18 — Reiniciar após o encerramento

O sistema deve apresentar a dupla vencedora e o placar final e permitir iniciar uma nova partida.

**Casos de uso:** UC-014.
