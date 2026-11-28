# Truco Mineiro de Duas Duplas — Regras de Negócio

## Integrantes

- _(preencher com o nome e o RA dos integrantes)_

> Projeto adaptado do repositório [JamilyGSS/analise_sistemas_truco](https://github.com/JamilyGSS/analise_sistemas_truco) (Truco Paulista). Veja `ANALISE_DO_REPOSITORIO.md` para a comparação entre a referência paulista e este projeto mineiro.

## Como ler este documento

- 🔶 marca uma **decisão adotada**: um ponto em que as fontes de regras divergem ou não dizem nada. A escolha fica registrada para poder ser trocada.
- ⚙️ marca uma regra **configurável** (UC-024, RN-33).
- Cada regra aponta para os casos de uso de origem (`Origem`). Os requisitos funcionais e não funcionais apontam de volta para as regras.
- Fonte principal das regras do jogo físico: descrição do Truco Mineiro em [pagat.com](https://www.pagat.com/put/truco_br.html), confrontada com outras fontes brasileiras (manilhas fixas, mão valendo 2, Mão de Dez).

## Glossário

| Termo | Definição |
|---|---|
| **Partida** | Jogo completo, até uma dupla chegar a 12 pontos. |
| **Mão** (disputa) | Disputa em até 3 rodadas, com valor em pontos. |
| **Rodada** | Cada jogador joga uma carta e as 4 são comparadas. |
| **Manilha fixa** | Uma das 4 cartas mais fortes, sempre as mesmas: Zap, Copas, Espadilha e Pica-fumo. Não há Vira. |
| **Zap** | 4 de Paus, a carta mais forte do jogo. |
| **Copas** | 7 de Copas (também chamada Copilha ou Copeta). |
| **Espadilha** | Ás de Espadas. |
| **Pica-fumo** | 7 de Ouros, a menos forte das manilhas. |
| **Distribuidor (o "pé")** | Quem dá as cartas e joga por último na 1ª rodada. |
| **O "mão"** | Jogador à direita do distribuidor. Joga primeiro e pode recusar o 1º conjunto de cartas. |
| **Queimar** | Descartar as 3 cartas recebidas, mostrando-as a todos. |
| **Coberta** | Carta jogada virada para baixo (2ª e 3ª rodadas). Nunca vence. |
| **Empatar (cangar, melar, embuchar)** | Rodada em que as cartas mais fortes de duplas diferentes são iguais. |
| **Correr** | Recusar um pedido e entregar a mão. |
| **Valor vigente** | Pontos que a mão vale naquele momento. |
| **Mão de Dez** | Mão em que exatamente uma dupla tem 10 pontos (11 no perfil clássico, "Mão de Onze"). |
| **Mão de Ferro** | Mão em que as duas duplas têm 10 pontos (11 no perfil clássico), jogada no escuro. |

---

## RN-01 — Jogadores e duplas

**Regra:**
- A partida tem 4 jogadores identificados, em 2 duplas de 2 jogadores distintos.
- Cada jogador pertence a uma única dupla, e os parceiros ficam frente a frente.
- Só se inicia a partida com os 4 jogadores presentes e as duas duplas formadas.
- 🔶 As duplas não mudam depois de iniciada a partida.

**Origem:** UC-001, UC-002

---

## RN-02 — Partida, mão e rodada

**Regra:**
- A partida é uma sequência de mãos e termina quando uma dupla chega a 12 pontos (RN-16).
- O placar inicial é 0 × 0.
- A mão tem no máximo 3 rodadas.
- O jogo segue o **sentido anti-horário** e alterna as duplas a cada jogada.

**Origem:** UC-001, UC-012, UC-014

---

## RN-03 — Baralho

**Regra:**
- São 40 cartas: A, 2, 3, 4, 5, 6, 7, Q, J, K em 4 naipes (♦ Ouros, ♠ Espadas, ♥ Copas, ♣ Paus). É o baralho "sujo" ou "cheio".
- Não há 8, 9, 10 nem coringas.
- 🔶 Variantes de baralho (limpo de 27 cartas, coringa "três e meio", Família Real e Família Pobre) estão fora do escopo.

**Origem:** UC-003

---

## RN-04 — Força das cartas comuns

**Regra:**
- Da maior para a menor: **3, 2, A, K, J, Q, 7, 6, 5, 4**. A Dama (Q) vale menos que o Valete (J).
- O naipe não conta entre cartas comuns, e cartas de mesmo valor empatam.

**Origem:** UC-010

---

## RN-05 — Manilhas fixas

**Regra:**
- No Truco Mineiro **não há Vira**. As manilhas são sempre as mesmas 4 cartas e valem em todas as mãos.
- Da mais forte para a mais fraca:

| Posição | Carta | Nome |
|---|---|---|
| 1ª | 4 de Paus (4♣) | Zap |
| 2ª | 7 de Copas (7♥) | Copas |
| 3ª | Ás de Espadas (A♠) | Espadilha |
| 4ª | 7 de Ouros (7♦) | Pica-fumo |

- As 4 manilhas ficam sempre visíveis na tela como referência.

**Origem:** UC-010, UC-022

---

## RN-06 — Hierarquia da mão

**Regra:**
- As 4 manilhas vencem qualquer carta comum.
- Depois das manilhas valem as comuns de RN-04, e os naipes só distinguem as manilhas.
- A hierarquia completa tem **14 níveis**:

| Nível | Cartas |
|---|---|
| 1 | 4♣ (Zap) |
| 2 | 7♥ (Copas) |
| 3 | A♠ (Espadilha) |
| 4 | 7♦ (Pica-fumo) |
| 5 | os quatro 3 |
| 6 | os quatro 2 |
| 7 | A♥, A♣, A♦ |
| 8 | os quatro K |
| 9 | os quatro J |
| 10 | os quatro Q |
| 11 | 7♠, 7♣ |
| 12 | os quatro 6 |
| 13 | os quatro 5 |
| 14 | 4♥, 4♠, 4♦ |

- Uma carta coberta vale zero (RN-23).

**Origem:** UC-010

---

## RN-07 — Perfis de pontuação ⚙️

**Regra:**
- O valor da mão segue uma **escada** de 5 valores. Há dois perfis, escolhidos antes da partida (RN-33):

| | **Dobrada** 🔶 (padrão) | **Clássica** |
|---|---|---|
| Mão sem pedido | 2 | 1 |
| Truco | 4 | 3 |
| Seis | 6 | 6 |
| 3º aumento | **Dez** (10) | **Nove** (9) |
| Doze | 12 | 12 |
| Ponto da mão especial | 10 | 11 |
| Mão de Dez / Onze (jogada) | vale 4 | vale 3 |
| Correr da Mão de Dez / Onze | adversária recebe 2 | adversária recebe 1 |
| Mão de Ferro | vale 2 | vale 1 |

- 🔶 O perfil **Dobrada** é o padrão porque "a mão vale 2" é a contagem mais comum em Minas Gerais. O perfil **Clássica** é a contagem por tentos, de 1 em 1.
- 🔶 Algumas mesas jogam o 3º aumento do perfil Dobrada como "Nove" valendo 8. Essa variação não está implementada.
- Em todo o documento, "valor-base" é o primeiro valor da escada (2 ou 1) e "ponto especial" é 10 ou 11.

**Origem:** UC-006, UC-009, UC-012, UC-017, UC-018, UC-024

---

## RN-08 — Distribuição

**Regra:**
- A cada mão usa-se um baralho completo, embaralhado de novo. O embaralhamento digital substitui o embaralhar e o cortar do jogo físico.
- Cada jogador recebe 3 cartas, em conjuntos de 3, na ordem de jogo. As 12 cartas são distintas.
- As cartas são privadas e o placar acumulado é preservado.
- As 28 cartas que sobram ficam fora de jogo e ocultas (não há Vira).
- Se a distribuição falhar, nenhuma jogada é aceita até a correção.

**Origem:** UC-003

---

## RN-09 — Decisão do mão sobre as cartas recebidas

**Regra:**
- O **mão** recebe primeiro um conjunto de 3 cartas, vê as cartas e escolhe uma opção:
  - **Manter** as cartas.
  - **Passar ao parceiro:** as cartas vão viradas para o parceiro, sem que o distribuidor nem o parceiro dele as vejam. Só se pode passar **uma vez** por mão.
  - **Queimar:** as 3 cartas ficam à mostra de todos e são descartadas.
- Depois de passar ou queimar, o mão recebe um novo conjunto e decide de novo (sem poder passar outra vez, se já passou).
- 🔶 Passar e queimar somam no máximo **3 recusas**: o 4º conjunto precisa ser mantido.
- O parceiro que recebeu cartas passadas não recebe outro conjunto. Os demais jogadores recebem os seus conjuntos depois que o mão mantém o seu.
- Não vale na Mão de Dez, na Mão de Onze nem na Mão de Ferro.
- Cartas queimadas e o ato de passar são públicos e vão para o histórico. As cartas passadas nunca são reveladas aos adversários.

**Origem:** UC-015, UC-003

---

## RN-10 — Distribuidor, mão e ordem

**Regra:**
- 🔶 O distribuidor da 1ª mão é sorteado. Depois, o distribuidor passa ao jogador à sua direita, que é o mão da mão anterior.
- O mão joga primeiro na 1ª rodada, e o distribuidor joga por último.
- A ordem de jogo é anti-horária e alterna as duplas.
- Nas rodadas seguintes, abre a rodada quem jogou a **primeira das cartas mais fortes** da rodada anterior: o vencedor, ou, se a rodada empatou, quem lançou a primeira das cartas empatadas.

**Origem:** UC-019

---

## RN-11 — Preparação da mão

**Regra:** a preparação segue esta ordem:
1. Definir distribuidor, mão e ordem.
2. Verificar a Mão de Dez ou a Mão de Ferro pelo placar (RN-24, RN-26).
3. Distribuir as cartas, com a decisão do mão (RN-09) apenas em mão comum.
4. Tratar a Mão de Dez ou a Mão de Ferro, se houver.
5. Iniciar a 1ª rodada.

**Origem:** UC-019, UC-003, UC-015, UC-017, UC-018

---

## RN-12 — Jogada válida

**Regra:**
- A jogada é válida quando a partida está em andamento, é a vez do jogador, a carta está na mão dele e não há pedido de aposta ou decisão pendente.
- Não há obrigação de seguir naipe nem de vencer a carta anterior.
- A carta jogada sai da mão e não pode ser usada de novo.
- Cada jogador joga uma carta por rodada.

**Origem:** UC-005

---

## RN-13 — Vencedor da rodada

**Regra:**
- Vence a carta mais forte segundo RN-06.
- Se as mais fortes são de duplas diferentes e iguais, a rodada **empata**.
- Se as mais fortes são da mesma dupla, a dupla vence, e o vencedor individual é quem jogou primeiro entre elas.
- 🔶 Em rodada empatada, abre a próxima quem jogou a primeira das cartas empatadas (RN-10).

**Origem:** UC-010

---

## RN-14 — Resultado da mão

**Regra:** na mão sem pedido aceito (ou com o truco valendo pela mão inteira, RN-18), duas vitórias de rodada encerram a mão. Tabela (A e B são as duplas; E é empate; os casos de B são simétricos):

| 1ª | 2ª | 3ª | Vence a mão |
|---|---|---|---|
| A | A | — | A |
| A | E | — | A |
| E | A | — | A |
| A | B | A / B | A / B |
| A | B | E | A (venceu a 1ª) |
| E | E | A / B | A / B |
| E | E | E | ninguém (RN-15) |

**Origem:** UC-011

---

## RN-15 — Mão empatada

**Regra:**
- 🔶 Se as 3 rodadas empatam, ninguém pontua, o placar não muda e começa nova mão com o próximo distribuidor.
- Na Mão de Dez, a dupla continua com o ponto especial e a próxima mão é de Dez de novo. Na Mão de Ferro, joga-se nova Mão de Ferro (RN-27).
- 🔶 Variantes (a dupla do distribuidor vence, o valor acumula para a próxima mão, o mesmo distribuidor repete) não estão implementadas.

**Origem:** UC-010, UC-011

---

## RN-16 — Pontuação

**Regra:**
- A mão começa valendo o valor-base (RN-07), e os valores possíveis são os da escada do perfil.
- O vencedor recebe o valor vigente, o perdedor nada, e o placar nunca diminui.
- 🔶 O placar de cada dupla é limitado a 12.
- A dupla que chega a 12 vence a partida.
- O fim é verificado antes de preparar nova mão, e depois dele nenhuma jogada é aceita.
- Consultar o placar não o altera.

**Origem:** UC-012, UC-013, UC-014

---

## RN-17 — Quando pedir truco ou aumento

**Regra:**
- 🔶 Só se pode pedir na vez do jogador, **antes de jogar a carta**, com a mão em andamento e sem decisão de aposta pendente. Quem pediu espera a resposta antes de jogar.
- Não é permitido na Mão de Dez, na Mão de Onze nem na Mão de Ferro. No jogo físico o pedido irregular é penalizado; no sistema ele é **bloqueado** com o motivo.
- O pedido pode ser feito em qualquer rodada.
- No escopo "rodada" (RN-18), não há novo pedido na rodada em que um pedido já foi aceito.

**Origem:** UC-006, UC-017, UC-018

---

## RN-18 — Escopo do truco ⚙️

**Regra:** o truco pode valer pela **rodada atual** (padrão, tradição mineira) ou pela **mão inteira** (RN-33).

**Escopo "rodada" 🔶 (padrão):**
- O pedido é uma aposta sobre a **rodada em que foi feito**. Aceito o valor final, quem vencer essa rodada vence a mão com esse valor, ainda que a outra dupla tivesse ganhado a rodada anterior.
- Depois do pedido aceito, os jogadores que faltam jogam suas cartas sem novas apostas.

| Rodada trucada termina… | Resultado |
|---|---|
| Vencida por uma dupla | Essa dupla vence a mão. |
| Empatada, e alguma carta das mais fortes foi jogada **antes** do pedido | Perde a mão a dupla que fez o **último pedido**. |
| Empatada, e as cartas mais fortes foram jogadas **depois** do pedido | Empate real: a rodada seguinte decide a mão, com o mesmo valor. |
| 3ª rodada empatada | Mão empatada (RN-15). |

**Escopo "mão":** o valor aceito vale para a mão toda, e o resultado segue RN-14.

**Origem:** UC-006, UC-007, UC-011, UC-024

---

## RN-19 — Sequência e alternância

**Regra:**
- Os pedidos seguem a escada do perfil, sem pular etapas: **Truco → Seis → Dez (ou Nove) → Doze**.
- O pedido de um jogador vale para a dupla.
- 🔶 Só a dupla que não fez o último pedido pode pedir o seguinte.

**Origem:** UC-009

---

## RN-20 — Respostas ao pedido

**Regra:**
- 🔶 Qualquer integrante da dupla adversária responde por ela, a primeira resposta vale, e enquanto o pedido está pendente ninguém joga carta.
- **Aceitar:** o valor vigente passa ao valor pedido e o jogo continua.
- **Aumentar:** aceita o pedido atual e propõe o seguinte, e a dupla que pediu primeiro responde.
- **Correr:** encerra a mão (RN-21).

**Origem:** UC-007, UC-008, UC-009

---

## RN-21 — Pontos ao correr

**Regra:** quem pediu vence a mão e recebe o valor vigente antes do pedido recusado. As cartas que não foram jogadas continuam ocultas.

| Pedido recusado | Truco | Seis | 3º aumento | Doze |
|---|---|---|---|---|
| **Perfil Dobrada** (pedido → pontos) | 4 → **2** | 6 → **4** | 10 → **6** | 12 → **10** |
| **Perfil Clássica** (pedido → pontos) | 3 → **1** | 6 → **3** | 9 → **6** | 12 → **9** |

**Origem:** UC-008, UC-009

---

## RN-22 — Limites do pedido

**Regra:**
- O valor máximo é 12, e com a mão valendo 12 não há aumento.
- 🔶 Uma dupla não pode aumentar quando aceitar o valor em vigor já lhe daria a vitória da partida. Exemplo (perfil Clássica, 7 × 5): a dupla de 7 pede truco, a de 5 pede seis; a dupla de 7 não pode pedir nove, porque 7 + 6 já chega a 12.
- Um pedido ou uma aceitação registrados não podem ser desfeitos.
- O valor vigente vale para a mão inteira.
- Pedido inválido é rejeitado com o motivo, e sequência errada informa o aumento permitido.

**Origem:** UC-006, UC-009

---

## RN-23 — Carta coberta

**Regra:**
- Só pode ser jogada na 2ª e na 3ª rodada, nunca na 1ª nem na Mão de Ferro.
- Fica virada na mesa e **nunca vence**: vale zero na comparação, perde para qualquer carta aberta e empata com outra coberta.
- 🔶 Seu valor nunca é revelado, nem ao parceiro nem no histórico.
- Se não for possível ocultá-la, a jogada é cancelada.
- 🔶 A variante que proíbe cobrir depois de rodada empatada não está implementada.

**Origem:** UC-016

---

## RN-24 — Mão de Dez (ou Onze): condição e decisão

**Regra:**
- É Mão de Dez quando, no início da mão, **exatamente uma** dupla tem o ponto especial (10 no perfil Dobrada, 11 no Clássica, quando se chama Mão de Onze) e a outra tem menos. Com os dois no ponto especial vale RN-26.
- Não há passar nem queimar (RN-09).
- Antes de jogar, só os dois integrantes da dupla com o ponto especial podem ver as cartas um do outro, sem conversar.
- A dupla decide **jogar** ou **correr**, e a decisão precisa ser confirmada.

**Origem:** UC-017, UC-004

---

## RN-25 — Mão de Dez (ou Onze): resultado

**Regra:**
- Se joga, a mão vale o 2º valor da escada (**4** no perfil Dobrada, **3** no Clássica). 🔶 Nenhuma dupla pode pedir truco nem aumento.
- Se a dupla vence a mão, recebe esse valor e vence a partida. Se perde, a adversária recebe esse valor.
- Se corre, a mão termina sem jogadas e a adversária recebe o valor-base (**2** ou **1**). Se com isso ela chegar ao ponto especial, a próxima mão é de Ferro.
- 🔶 Se as 3 rodadas empatam, a dupla continua com o ponto especial e a próxima mão é de Dez de novo.

**Origem:** UC-017

---

## RN-26 — Mão de Ferro: regras

**Regra:**
- É Mão de Ferro quando as duas duplas têm o ponto especial no início da mão.
- O jogo é no escuro. 🔶 Ninguém vê as próprias cartas nem as do parceiro, escolhe uma posição da mão, e a carta é aberta na mesa ao ser jogada.
- As manilhas valem normalmente.
- Não há carta coberta, truco, aumento, correr, sinais, passar nem queimar.

**Origem:** UC-018, UC-005, UC-016

---

## RN-27 — Mão de Ferro: resultado

**Regra:**
- 🔶 A mão vale o valor-base (2 ou 1), e quem a vence vence a partida (10 + 2 ou 11 + 1 = 12).
- Se as 3 rodadas empatam, o placar fica como está e joga-se nova Mão de Ferro, com redistribuição e outro distribuidor.
- 🔶 A variante em que se pode ver as próprias cartas, mas não as dos outros, não está implementada.

**Origem:** UC-018

---

## RN-28 — Visibilidade

**Regra:**
- A mão de um jogador é visível só para ele.
- Cartas jogadas abertas e **cartas queimadas** são públicas. As manilhas fixas são sempre visíveis como referência. Cartas cobertas nunca mostram o valor.
- Exceções: a dupla com o ponto especial se vê (RN-24), e na Mão de Ferro nem o dono vê as cartas.
- Cartas passadas ao parceiro (RN-09) e cartas que sobrarem ao fim da mão continuam ocultas dos adversários.
- Jogador não identificado não vê cartas privadas.
- O histórico e as mensagens não revelam cartas privadas nem cobertas.

**Origem:** UC-004, UC-005, UC-015, UC-016, UC-023

---

## RN-29 — Sinais ao parceiro

**Regra:**
- Os sinais são visuais, predefinidos e sem texto livre (mínimo: "Tenho o Zap", "Tenho Copas", "Tenho a Espadilha", "Tenho o Pica-fumo", "Peça truco", "Estou fraco"). O jogo físico permite gestos combinados, mas não falar de cartas específicas.
- Chegam só ao parceiro e não alteram cartas, rodada, valor ou placar.
- 🔶 Não aparecem no histórico, são configuráveis (padrão: habilitados) e ficam indisponíveis na Mão de Ferro.
- O sistema não verifica se o sinal é verdadeiro.
- Com o parceiro desconectado, o sinal não é entregue e o remetente é avisado.

**Origem:** UC-020

---

## RN-30 — Desconexão e reconexão

**Regra:**
- Desconectar não é desistir: o jogador mantém posição, cartas e dupla, e o sistema registra o estado o tempo todo.
- A reconexão exige identificação válida e partida ativa.
- Ao voltar, o jogador recebe só as informações a que tem direito, sem repetir jogadas já registradas, e fora da vez apenas acompanha.
- 🔶 Se for a vez do desconectado, a partida aguarda, sem jogada automática (com tempo máximo configurável).
- Partida encerrada ou estado irrecuperável impedem a reconexão.

**Origem:** UC-021, UC-019

---

## RN-31 — Histórico

**Regra:**
- O sistema registra: início e configuração, duplas, distribuidor e mão, decisões do mão (manter, passar, queimar, com as cartas queimadas), jogadas (cobertas sem valor), pedidos e respostas, resultados de rodada e mão, pontos, Dez/Onze e Ferro, desconexões e fim da partida.
- Cada registro traz ordem, jogador, dupla, mão, rodada e descrição.
- Nada é editado ou apagado.
- Os mais recentes aparecem primeiro, e a consulta não altera a partida.
- Ele se atualiza durante o jogo e fica completo depois do fim.
- Sem eventos, informa que não há ações além do início.

**Origem:** UC-023

---

## RN-32 — Ajuda contextual

**Regra:**
- Mostra um resumo curto das regras do estado atual (rodada, valor da mão, manilhas fixas, escopo do truco, Dez/Onze ou Ferro), com acesso à explicação completa.
- Sem condição especial, mostra as regras gerais. Com condição especial, destaca-a.
- Sem estado disponível, oferece as regras gerais.
- Consultar não altera a partida nem bloqueia a mesa.

**Origem:** UC-022

---

## RN-33 — Configuração das variantes ⚙️

**Regra:**
- Antes de iniciar, os jogadores escolhem o **perfil de pontuação** (Dobrada ou Clássica, RN-07) e o **escopo do truco** (rodada ou mão, RN-18).
- 🔶 Os padrões são Dobrada e rodada.
- A configuração é mostrada a todos, fica registrada no histórico e **não muda durante a partida**.
- Todas as regras que variam ficam em configuração central, e não espalhadas pelo código.

**Origem:** UC-024, UC-001

---

## RN-34 — Invariantes

**Regra:** são sempre verdadeiros:
- As 12 cartas dos jogadores são 12 cartas diferentes.
- As manilhas são sempre 4♣, 7♥, A♠ e 7♦, nesta ordem de força.
- Ninguém tem mais de 3 cartas nem joga mais de 3 vezes por mão.
- Carta jogada ou queimada não volta nem é jogada de novo.
- O valor da mão pertence à escada do perfil (e é o 2º valor na Mão de Dez/Onze, o valor-base na Mão de Ferro).
- Há no máximo uma decisão pendente.
- O placar é não decrescente e no máximo 12.
- Mão decidida ou partida encerrada não aceitam jogadas.
- Estado inconsistente nunca produz vencedor.
- Há no máximo 4 cartas na mesa por rodada.
- Não há carta coberta na 1ª rodada nem na Mão de Ferro.

**Origem:** todos os casos de uso

---

## Variações do jogo físico fora do escopo

Estas variações existem em mesas reais, mas não fazem parte desta modelagem: baralho limpo de 27 cartas, coringa ("três e meio"), Família Real e Família Pobre, cortar o baralho para escolher "desce" ou "sobe", penalidades de 1 tento por irregularidade (o sistema bloqueia a ação irregular), partida de 2 jogadores, e o 3º aumento do perfil Dobrada valendo 8.
