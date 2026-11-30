# Truco Mineiro em Duplas — Casos de Uso

Os identificadores deste documento correspondem aos identificadores do diagrama de casos de uso e às referências citadas em `RegrasDeNegocio.md`.

## Atores

- **Jogador:** pessoa que configura a partida e controla um dos quatro lugares. No protótipo entregue, somente o primeiro lugar é controlado diretamente por uma pessoa; os outros três são bots.
- **Sistema:** executa as regras, controla os turnos, apresenta a interface e toma as decisões dos bots.

## Casos de uso

### UC-001 — Iniciar partida
O jogador solicita uma nova partida. O sistema prepara o estado inicial, placar zerado e inicia a primeira mão. A configuração dos participantes e variantes ocorre antes da inicialização.

### UC-002 — Formar duplas
O jogador informa os quatro nomes e escolhe a dupla de cada participante. O sistema valida nomes preenchidos e distintos e exige exatamente dois participantes em cada dupla.

### UC-003 — Distribuir cartas
O sistema prepara e embaralha o baralho de 40 cartas e distribui três cartas para cada participante. As cartas dos demais participantes permanecem ocultas na interface.

### UC-004 — Visualizar cartas
O sistema apresenta as cartas do participante controlado pelo jogador. As cartas dos bots permanecem ocultas, exceto nas situações especiais previstas nas regras.

### UC-005 — Jogar carta
Na vez do jogador, o sistema permite selecionar uma carta disponível, registra a jogada, remove a carta da mão e atualiza a mesa. Quando os quatro participantes jogam, o sistema determina o resultado da rodada.

### UC-006 — Pedir truco
Na sua vez e quando não há decisão pendente, o participante pode solicitar o próximo aumento permitido. O sistema verifica as restrições e apresenta a solicitação à dupla adversária.

### UC-007 — Aceitar truco
Diante de um pedido pendente, a dupla adversária pode aceitar o valor proposto. O sistema atualiza o valor da mão e retoma a partida.

### UC-008 — Correr do truco
Diante de um pedido pendente, a dupla adversária pode correr. O sistema encerra a mão e atribui à dupla que pediu o valor vigente antes do pedido recusado.

### UC-009 — Aumentar aposta
Quando permitido, a dupla que responde pode propor o próximo aumento da sequência. O sistema atualiza o pedido pendente e aguarda a resposta da outra dupla.

### UC-010 — Determinar vencedor da rodada
Após as quatro jogadas, o sistema compara as cartas pela hierarquia do Truco Mineiro, considera cartas cobertas como zero e identifica a dupla vencedora ou o empate.

### UC-011 — Determinar vencedor da mão
O sistema analisa os resultados das rodadas e aplica as regras de desempate para decidir a mão. Se ainda não houver resultado, inicia a rodada seguinte.

### UC-012 — Atualizar pontuação
Ao fim da mão, o sistema soma os pontos à dupla vencedora conforme o perfil selecionado e atualiza o placar.

### UC-013 — Consultar placar
O jogador consulta a pontuação atual das duas duplas. A consulta não altera a partida.

### UC-014 — Encerrar partida
Quando uma dupla alcança 12 pontos, o sistema encerra a partida, apresenta a vencedora e o placar final e permite iniciar outra partida.

### UC-015 — Decidir sobre as cartas recebidas
Na mão comum, o jogador mão pode manter as cartas, passá-las ao parceiro uma vez ou queimá-las, respeitando o limite de recusas. O sistema registra a decisão e continua a distribuição.

### UC-016 — Jogar carta coberta
Nas rodadas permitidas e fora da Mão de Ferro, o jogador pode optar por jogar uma carta coberta. O sistema oculta seu valor e considera força zero na comparação.

### UC-017 — Gerenciar Mão de Dez ou Mão de Onze
Quando uma dupla alcança o ponto especial do perfil selecionado, o sistema identifica a situação e apresenta a decisão de jogar ou correr. Na implementação, a decisão interativa é apresentada ao jogador quando sua dupla está na situação especial.

### UC-018 — Gerenciar Mão de Ferro
Quando as duas duplas alcançam o ponto especial, o sistema inicia a Mão de Ferro, oculta as cartas inclusive de seus donos e bloqueia truco e carta coberta.

### UC-019 — Alternar distribuidor e ordem
O sistema sorteia o distribuidor inicial, alterna o distribuidor nas mãos seguintes e define a ordem anti-horária de jogo.

### UC-020 — Enviar sinais ao parceiro
O jogador seleciona um sinal visual predefinido. No protótipo local, o recurso é apenas uma interação visual e não transmite mensagens por rede.

### UC-021 — Reconectar jogador (simulação local)
O jogador pode simular uma interrupção e retomar a execução na mesma página. Não há conexão de rede, autenticação ou reconexão entre dispositivos.

### UC-022 — Consultar regras da jogada
O jogador abre a ajuda contextual para consultar informações sobre a situação atual, sem alterar o estado da partida.

### UC-023 — Consultar histórico de ações
O jogador consulta os registros das ações realizadas durante a partida. O histórico é mantido na execução atual e não é salvo permanentemente.

### UC-024 — Configurar variantes da partida
Antes de iniciar, o jogador seleciona o perfil de pontuação (Dobrada ou Clássica) e o escopo do truco (rodada atual ou mão inteira). As opções permanecem fixas durante a partida.

## Limites do protótipo

A aplicação é local e controlada por uma pessoa contra três bots. Os casos de uso relacionados a sinais e reconexão não representam comunicação real entre jogadores. Não há servidor, autenticação, partidas online nem armazenamento permanente.
