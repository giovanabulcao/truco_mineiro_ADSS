# Análise da referência e adequação do projeto

## Repositório de referência

Foi utilizada como referência de organização a estrutura do repositório [JamilyGSS/analise_sistemas_truco](https://github.com/JamilyGSS/analise_sistemas_truco). O material de referência descreve **Truco Paulista** e apresenta README, casos de uso, regras de negócio, requisitos funcionais, requisitos não funcionais e diagrama de casos de uso.

O projeto entregue aqui é de **Truco Mineiro**. Portanto, a referência foi usada para orientar a documentação e a separação dos assuntos, não para substituir as regras específicas do Mineiro.

## Diferenças de regras que foram preservadas

| Assunto | Referência paulista | Projeto mineiro |
|---|---|---|
| Manilhas | Definidas pelo Vira de cada mão | Fixas: 4♣, 7♥, A♠ e 7♦ |
| Vira | Revelado a cada mão | Não existe Vira |
| Ordem de força | Depende das manilhas geradas pelo Vira | Manilhas fixas; cartas comuns seguem 3, 2, A, K, J, Q, 7, 6, 5, 4 |
| Pontuação | Escada descrita na documentação paulista | Perfis configuráveis Dobrada (2, 4, 6, 10, 12) e Clássica (1, 3, 6, 9, 12) |
| Mão especial | Mão de Onze e Mão de Ferro | Mão de Dez no perfil Dobrada e Mão de Onze no Clássico; Mão de Ferro correspondente |

## Ajustes realizados na organização

- Reunidos os arquivos de documentação na pasta `docs/`.
- Mantido o HTML do jogo na raiz para facilitar a execução por duplo clique.
- Reunidos os testes em `tests/`, que é a localização esperada pelos caminhos relativos dos próprios testes.
- Reunidos os arquivos do diagrama em `diagramas/` e o gerador em `scripts/`.
- Corrigido o caminho de saída do gerador Python: agora ele grava o SVG dentro de `diagramas/`, independentemente da pasta de onde o comando é executado.
- Criado este documento para substituir a referência quebrada que existia no texto das regras.
- Criados README, casos de uso e requisitos alinhados ao funcionamento real do protótipo.

## Escopo real da implementação

O HTML implementa um protótipo local para uma pessoa jogar contra três bots. Os nomes e as duplas podem ser configurados antes da partida. O programa contém distribuição, comparação das cartas, rodadas, apostas, pontuação, mãos especiais, cartas cobertas, sinais visuais, histórico, regras contextuais, sons/animações e uma simulação de pausa/reconexão.

Alguns itens descritos no modelo de regras são mais amplos que o protótipo. Em particular, não existe conexão real entre jogadores, servidor, autenticação, sincronização entre dispositivos ou armazenamento permanente. A função de reconexão apenas pausa e retoma a execução local. Os sinais são recursos visuais locais e não constituem comunicação em rede.

Por isso, os requisitos deste pacote distinguem o que está implementado do que seria uma evolução futura. A documentação não deve apresentar recursos de rede ou persistência como se já existissem.

## Decisão sobre JavaScript

O JavaScript foi mantido em um único arquivo HTML, sem bibliotecas externas. Ele é necessário para executar as regras, controlar o estado da partida, responder às ações, fazer os bots jogarem e atualizar a interface. A simplificação adequada aqui é evitar frameworks, dependências e separação excessiva em muitos arquivos, não remover a lógica que faz o jogo funcionar.
