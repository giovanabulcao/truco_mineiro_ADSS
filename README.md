# Truco Mineiro em Duplas

Projeto acadêmico de um jogo de **Truco Mineiro**, com quatro participantes distribuídos em duas duplas. A aplicação funciona localmente no navegador: uma pessoa joga e os outros três participantes são controlados pelo próprio programa.

> **Atenção ao escopo:** este projeto não é um jogo online. Não há servidor, cadastro de contas, comunicação entre computadores ou persistência de partidas. A opção de reconexão é uma simulação de pausa e retomada na mesma página.

## Como executar

1. Baixe ou extraia esta pasta.
2. Abra `Truco_Mineiro.html` em um navegador atualizado (Firefox, Chrome ou Chromium).
3. Informe os quatro nomes, selecione duas pessoas para cada dupla e escolha as variantes.
4. Clique em **Iniciar partida**. Você controla o primeiro participante da Dupla 1; os outros três são bots.

Não é necessário instalar Node.js, npm, bibliotecas ou frameworks para jogar.

## Organização dos arquivos

```text
truco_mineiro_revisado/
├── README.md
├── Truco_Mineiro.html
├── docs/
│   ├── ANALISE_DO_REPOSITORIO.md
│   ├── CasosDeUso.md
│   ├── RegrasDeNegocio.md
│   ├── RequisitosFuncionais.md
│   └── RequisitosNaoFuncionais.md
├── diagramas/
│   ├── diagrama_casos_de_uso.pdf
│   ├── diagrama_casos_de_uso.png
│   └── diagrama_casos_de_uso.svg
├── scripts/
│   └── gerar_diagrama.py
└── tests/
    ├── motor.test.js
    └── simulacao.test.js
```

## Regras principais adotadas

- Baralho de 40 cartas: A, 2, 3, 4, 5, 6, 7, Q, J e K nos quatro naipes.
- Manilhas fixas, sem Vira: Zap (4♣), Copas (7♥), Espadilha (A♠) e Pica-fumo (7♦).
- Força das cartas comuns: 3, 2, A, K, J, Q, 7, 6, 5 e 4.
- Partida até 12 pontos, com perfis de pontuação Dobrada ou Clássica.
- Truco pode valer pela rodada atual ou pela mão inteira, conforme a opção selecionada.
- Mão de Dez/Onze, Mão de Ferro, cartas cobertas, sinais e histórico.

A descrição detalhada está em [`docs/RegrasDeNegocio.md`](docs/RegrasDeNegocio.md). As decisões que diferenciam o Truco Mineiro da referência paulista estão em [`docs/ANALISE_DO_REPOSITORIO.md`](docs/ANALISE_DO_REPOSITORIO.md).

## Tecnologias

- **HTML:** estrutura da página.
- **CSS:** aparência, organização e animações.
- **JavaScript puro (vanilla):** regras, turnos, bots e interação. O código foi mantido sem frameworks e sem bibliotecas externas.
- **Python 3 (opcional):** usado somente para regenerar o diagrama SVG.

O JavaScript não foi removido porque a distribuição das cartas, validação das jogadas, comparação das cartas, apostas e comportamento dos bots precisam de lógica de programação. Removê-lo deixaria o jogo apenas visual, sem funcionamento.

## Testes

Os testes automatizados do motor de regras não exigem dependências:

```bash
node tests/motor.test.js
```

O teste de simulação da interface usa `jsdom`. Para executá-lo, instale a dependência de desenvolvimento e informe quantas partidas deseja simular por configuração:

```bash
npm install --no-save jsdom
node tests/simulacao.test.js 6
```

O jogo em si não depende do Node.js nem do `jsdom`; essas ferramentas são somente para testes.

## Gerar novamente o diagrama

Com Python 3:

```bash
python3 scripts/gerar_diagrama.py
```

O script grava o SVG em `diagramas/diagrama_casos_de_uso.svg`. Os arquivos PDF e PNG incluídos são as versões já fornecidas no projeto.

## Referência utilizada

A estrutura de documentação foi inspirada no repositório [JamilyGSS/analise_sistemas_truco](https://github.com/JamilyGSS/analise_sistemas_truco), que trata de **Truco Paulista**. As regras do jogo de referência não foram copiadas como se fossem regras mineiras: as diferenças foram registradas na análise e nas regras de negócio deste projeto.
