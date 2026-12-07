# Caso medido: 3 pares antes e depois

Mesmo assunto, mesmo gerador, mesmo formato. Muda só o prompt: à esquerda o pedido comum, à direita o pedido com a linguagem de câmera e luz do kit.

- **Data:** 07/12/2026, imagens prontas entre 00:02 e 00:04 (horário de Brasília).
- **Gerador:** Codex `image_gen`, pela assinatura do Codex (CLI `codex-cli 0.174.0`), sem API.
- **Formato:** horizontal 3:2, 1536 × 1024, igual nos dois lados.
- **Como foi pedido:** os dois lados de cada par passaram pelo mesmo envelope curto ("passe ao gerador exatamente o pedido abaixo, palavra por palavra, sem acrescentar estilo"). O script está em [`../ferramentas/gerar_exemplos.py`](../ferramentas/gerar_exemplos.py) e os prompts em [`pares.json`](pares.json).
- **Texto enviado ao gerador:** o Codex respondeu com o texto que enviou, e ele é idêntico ao prompt nos 6 casos (arquivos `*.enviado.txt`).
- **Tentativas:** 1 por prompt. É a **primeira imagem** de cada um, sem escolher a melhor.
- **Tempo:** de 49 a 74 segundos por imagem.

Para gerar de novo: `python3 ferramentas/gerar_exemplos.py exemplos/pares.json exemplos/` (precisa do Codex instalado e logado; pula o que já existe). O resultado vai ser outro: o gerador não repete a mesma imagem.

## Par 1 · Retrato

![Retrato: comum × fotógrafo](retrato-antes-depois.jpg)

| | Prompt |
|---|---|
| Comum | `Foto de uma mulher sorrindo no escritório.` |
| Fotógrafo | `Retrato em primeiro plano de uma mulher de uns 40 anos sorrindo, sentada à mesa de um escritório pequeno. Câmera na altura dos olhos, lente 85 mm, abertura f/1.8, fundo bem desfocado. Luz suave de janela vindo da esquerda, esquema Rembrandt com um pequeno triângulo de luz na bochecha do lado da sombra. Luz do dia em torno de 5000 K. Paleta de cinza, bege e azul suave.` |

**O que mudou, olhando as duas:** o comum saiu em plano médio, com o escritório nítido atrás e luz de teto branca. O de fotógrafo veio mais perto (do peito para cima), com o fundo bem desfocado, luz de janela pela esquerda e as cores pedidas (blusa azul, fundo cinza e bege).
**O que não obedeceu:** o triângulo de luz do esquema Rembrandt não aparece com clareza; a luz ficou mais de frente. A mão no queixo não foi pedida: o gerador acrescentou.

## Par 2 · Produto

![Produto: comum × fotógrafo](produto-antes-depois.jpg)

| | Prompt |
|---|---|
| Comum | `Foto de um pote de mel na mesa.` |
| Fotógrafo | `Plano de detalhe de um pote de vidro com mel e uma colher de madeira sobre uma mesa de madeira escura. Câmera um pouco acima, a uns 30 graus. Lente 50 mm, abertura f/2.8, só a frente do pote em foco. Contraluz de fim de tarde atrás do pote: a luz atravessa o mel e acende a cor âmbar, com um recorte de luz na borda do vidro. Luz quente, uns 3500 K. Fundo escuro e limpo. Paleta âmbar, marrom e preto.` |

**O que mudou:** o comum é uma foto de mesa de casa, com pano, vaso e cadeira competindo com o pote, e o gerador inventou um rótulo escrito "Mel". O de fotógrafo tem a luz atravessando o mel, o recorte de luz na borda do vidro, o fundo escuro e a colher pedida.
**O que não obedeceu bem:** a colher, que está mais longe, ainda aparece quase nítida; o "só a frente em foco" ficou suave.

## Par 3 · Ambiente

![Ambiente: comum × fotógrafo](ambiente-antes-depois.jpg)

| | Prompt |
|---|---|
| Comum | `Foto de uma rua de cidade à noite.` |
| Fotógrafo | `Plano geral de uma rua estreita de paralelepípedos com sobrados antigos, na hora azul, logo depois do pôr do sol. Câmera baixa, contra-plongée leve, lente 24 mm, tudo em foco de perto a longe. Céu azul profundo, uns 9000 K, e janelas e postes com luz quente de 2700 K. Chão molhado refletindo as luzes. Uma pessoa caminhando ao longe, com rastro leve de movimento, velocidade de 1/15 s.` |

**O que mudou:** o comum é uma avenida de noite com poste branco e carros, sem ponto de interesse. O de fotógrafo tem o céu azul da hora azul contra as janelas laranja, o chão molhado refletindo, a câmera baixa e a rua em perspectiva longa de lente grande-angular.
**O que não obedeceu bem:** o rastro da pessoa ao longe é leve, quase imperceptível. A igreja no fim da rua não foi pedida.

## O que este caso mostra (e o que não mostra)

- Mostra que, **no mesmo gerador**, as palavras de câmera e luz mudaram plano, foco, direção da luz e cor de forma visível nos 3 pares.
- O prompt comum não saiu "feio": saiu **sem decisão**. Quem decidiu o plano, a luz e o fundo foi o gerador.
- Não mostra que todo gerador obedece igual. Cada gerador lê lente, abertura e Kelvin do seu jeito, e alguns detalhes (o triângulo de Rembrandt, o foco só na frente, o rastro de 1/15 s) foram atendidos só em parte.
- São 3 pares, 1 tentativa cada. É um exemplo, não uma estatística.

## Arquivos

| Arquivo | O que é |
|---|---|
| `retrato-comum.png`, `retrato-fotografo.png` | par 1 |
| `produto-comum.png`, `produto-fotografo.png` | par 2 |
| `ambiente-comum.png`, `ambiente-fotografo.png` | par 3 |
| `*-antes-depois.jpg` | os dois lados juntos, para mostrar |
| `*.enviado.txt` | o texto que o Codex disse ter enviado ao gerador |
| `pares.json` | os 6 prompts |
