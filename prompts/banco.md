# Banco de 20 prompts: comum × de fotógrafo

Cada prompt tem duas versões: a **comum**, que quase todo mundo escreve, e a **de fotógrafo**, com plano, ângulo, lente, luz e cor. Copie, troque o assunto pelo seu e ajuste.

**Como foram testados.** Em 07/12/2026 as 40 versões (20 comuns e 20 de fotógrafo) foram geradas no Codex `image_gen`, pela assinatura, formato 3:2, **1 tentativa cada, a primeira imagem**, sem escolher a melhor. As miniaturas estão em [`testes/`](testes/) (38 de 40: duas versões comuns ficaram fora por lembrarem marcas de terceiros, veja P2 e P3) e a coluna "O que obedeceu" diz o que se viu na imagem. Em outro gerador, o resultado vai ser outro: nem todo modelo obedece lente, abertura ou Kelvin do mesmo jeito.

Os pares R1, P1 e A1 são o caso medido do kit, em tamanho grande: [`../exemplos/README.md`](../exemplos/README.md).

Uma coisa que apareceu nas 20 versões comuns: sem direção, o gerador escolheu quase sempre foto de celular, luz do lugar e fundo cheio. Não saiu feio; saiu sem decisão.

## Retrato

### R1 · Retrato no escritório

**Comum:** `Foto de uma mulher sorrindo no escritório.`

**De fotógrafo:**

```
Retrato em primeiro plano de uma mulher de uns 40 anos sorrindo, sentada à mesa de um escritório pequeno. Câmera na altura dos olhos, lente 85 mm, abertura f/1.8, fundo bem desfocado. Luz suave de janela vindo da esquerda, esquema Rembrandt com um pequeno triângulo de luz na bochecha do lado da sombra. Luz do dia em torno de 5000 K. Paleta de cinza, bege e azul suave.
```

| Comum | De fotógrafo |
|---|---|
| ![comum](testes/R1-comum.jpg) | ![de fotógrafo](testes/R1-fotografo.jpg) |

**O que obedeceu:** Veio mais perto, fundo desfocado, luz de janela e as cores pedidas. O triângulo do Rembrandt não aparece claro; a mão no queixo o gerador pôs por conta própria.

### R2 · Retrato de artesão

**Comum:** `Foto de um homem trabalhando com madeira.`

**De fotógrafo:**

```
Plano médio de um marceneiro de uns 60 anos lixando uma cadeira de madeira na oficina, da cintura para cima. Lente 35 mm, abertura f/4, a oficina visível em volta. Luz de janela grande pela direita, poeira de madeira brilhando no ar. Luz quente de 3500 K. Paleta terrosa: marrom, bege e verde-oliva.
```

| Comum | De fotógrafo |
|---|---|
| ![comum](testes/R2-comum.jpg) | ![de fotógrafo](testes/R2-fotografo.jpg) |

**O que obedeceu:** Oficina em volta, janela à direita, poeira brilhando no ar, tons terrosos: obedeceu.

### R3 · Retrato de beleza

**Comum:** `Foto bonita do rosto de uma mulher.`

**De fotógrafo:**

```
Close do rosto de uma mulher de uns 30 anos, rosto inteiro no quadro, olhando para a câmera. Lente 85 mm, abertura f/2.8, olhos em foco. Luz borboleta, de frente e de cima, com uma sombra pequena embaixo do nariz. Pele natural com textura visível, maquiagem leve. Fundo liso cinza-claro. Luz neutra de 5500 K.
```

| Comum | De fotógrafo |
|---|---|
| ![comum](testes/R3-comum.jpg) | ![de fotógrafo](testes/R3-fotografo.jpg) |

**O que obedeceu:** Close, fundo cinza liso, pele com textura. A sombra de borboleta embaixo do nariz ficou discreta.

### R4 · Retrato com contraluz

**Comum:** `Foto de um rapaz no parque.`

**De fotógrafo:**

```
Primeiro plano de um rapaz de uns 25 anos no parque, do peito para cima, olhando para o lado. Hora dourada, sol baixo atrás dele recortando o cabelo e os ombros com uma borda de luz. Lente 135 mm, abertura f/2, árvores do fundo comprimidas e desfocadas. Paleta análoga de dourado, laranja e verde.
```

| Comum | De fotógrafo |
|---|---|
| ![comum](testes/R4-comum.jpg) | ![de fotógrafo](testes/R4-fotografo.jpg) |

**O que obedeceu:** Contraluz dourado desenhando o cabelo e os ombros, fundo de árvores desfocado: obedeceu.

## Produto

### P1 · Pote de mel

**Comum:** `Foto de um pote de mel na mesa.`

**De fotógrafo:**

```
Plano de detalhe de um pote de vidro com mel e uma colher de madeira sobre uma mesa de madeira escura. Câmera um pouco acima, a uns 30 graus. Lente 50 mm, abertura f/2.8, só a frente do pote em foco. Contraluz de fim de tarde atrás do pote: a luz atravessa o mel e acende a cor âmbar, com um recorte de luz na borda do vidro. Luz quente, uns 3500 K. Fundo escuro e limpo. Paleta âmbar, marrom e preto.
```

| Comum | De fotógrafo |
|---|---|
| ![comum](testes/P1-comum.jpg) | ![de fotógrafo](testes/P1-fotografo.jpg) |

**O que obedeceu:** A luz atravessa o mel, borda do vidro acesa, fundo escuro. A colher, mais longe, saiu quase nítida.

### P2 · Tênis

**Comum:** `Foto de um tênis branco.`

**De fotógrafo:**

```
Um tênis branco de corrida, inteiro no quadro, apoiado num bloco de concreto. Câmera baixa, na altura da sola, lente 85 mm, abertura f/5.6, o tênis todo nítido. Luz dura de lado vindo da esquerda, sombra de borda marcada no concreto. Fundo liso azul-claro. Paleta complementar de azul-claro e laranja no cadarço.
```

| Comum | De fotógrafo |
|---|---|
| (imagem fora do kit: veja a nota) | ![de fotógrafo](testes/P2-fotografo.jpg) |

**O que obedeceu:** Fundo azul-claro, bloco de concreto, cadarço laranja. A sombra de luz dura no concreto ficou fraca. A versão comum ("Foto de um tênis branco.") saiu muito parecida com um modelo famoso de uma marca de terceiro; por cuidado, essa imagem não está no kit.

### P3 · Frasco de perfume

**Comum:** `Foto de um perfume.`

**De fotógrafo:**

```
Frasco de perfume liso de vidro transparente com líquido âmbar, sobre uma superfície de pedra escura com gotas de água. Plano de detalhe na altura do frasco, lente 85 mm, abertura f/4. Contraluz recortando as bordas do vidro e uma luz suave de lado. Fundo preto. Paleta monocromática em tons de âmbar.
```

| Comum | De fotógrafo |
|---|---|
| (imagem fora do kit: veja a nota) | ![de fotógrafo](testes/P3-fotografo.jpg) |

**O que obedeceu:** Vidro âmbar, fundo preto, pedra molhada: obedeceu. A versão comum ("Foto de um perfume.") saiu com o rótulo de uma marca real de terceiro; por isso essa imagem não está no kit. Pedido vago deixa o gerador copiar o que ele mais viu.

### P4 · Mesa posta de produto

**Comum:** `Foto de uma caneca de chá com biscoitos.`

**De fotógrafo:**

```
Vista de cima, a 90 graus, de uma caneca de chá verde e quatro biscoitos de aveia sobre um pano de linho cru. Lente 50 mm, abertura f/8, tudo em foco. Luz suave de janela vindo de cima à esquerda, sombras com transição gradual. Área livre na parte direita do quadro. Paleta pastel: menta, creme e bege.
```

| Comum | De fotógrafo |
|---|---|
| ![comum](testes/P4-comum.jpg) | ![de fotógrafo](testes/P4-fotografo.jpg) |

**O que obedeceu:** Vista de cima, linho, paleta pastel e área livre à direita: obedeceu.

## Comida

### C1 · Hambúrguer

**Comum:** `Foto de um hambúrguer.`

**De fotógrafo:**

```
Plano de detalhe de um hambúrguer artesanal com queijo derretendo pela lateral, numa tábua de madeira. Câmera na altura do prato, lente 85 mm, abertura f/2.8, a frente do hambúrguer em foco. Luz de janela pela esquerda e contraluz recortando o pão. Fundo escuro de restaurante desfocado. Luz quente de 3200 K.
```

| Comum | De fotógrafo |
|---|---|
| ![comum](testes/C1-comum.jpg) | ![de fotógrafo](testes/C1-fotografo.jpg) |

**O que obedeceu:** Queijo escorrendo, tábua, fundo de restaurante desfocado e luz quente: obedeceu.

### C2 · Mesa de café da manhã

**Comum:** `Foto de um café da manhã.`

**De fotógrafo:**

```
Vista de cima, a 90 graus, de uma mesa de café da manhã: pão francês, frutas cortadas, café coado numa xícara branca e manteiga. Lente 35 mm, abertura f/8, tudo em foco. Luz da manhã entrando pela janela da direita, sombras compridas e suaves. Toalha de algodão branco. Luz do dia de 5500 K. Paleta de amarelo, vermelho e branco.
```

| Comum | De fotógrafo |
|---|---|
| ![comum](testes/C2-comum.jpg) | ![de fotógrafo](testes/C2-fotografo.jpg) |

**O que obedeceu:** Vista de cima, luz da janela com sombras compridas, toalha branca: obedeceu (o mamão e as flores o gerador acrescentou).

### C3 · Bebida gelada

**Comum:** `Foto de um suco de laranja.`

**De fotógrafo:**

```
Copo alto de suco de laranja com gelo, gotas de água escorrendo pelo vidro, sobre uma mesa de mármore branco. Câmera na altura do copo, lente 85 mm, abertura f/2.8. Sol do meio-dia de lado, luz dura que atravessa o suco e projeta uma sombra laranja na mesa. Fundo azul-claro liso. Paleta complementar de laranja e azul.
```

| Comum | De fotógrafo |
|---|---|
| ![comum](testes/C3-comum.jpg) | ![de fotógrafo](testes/C3-fotografo.jpg) |

**O que obedeceu:** Fundo azul, mármore, luz dura atravessando o suco e sombra laranja na mesa: obedeceu.

### C4 · Prato quente

**Comum:** `Foto de uma sopa.`

**De fotógrafo:**

```
Plano médio de uma tigela de cerâmica com sopa de abóbora fumegante, vapor subindo, numa mesa de madeira rústica. Câmera de lado e um pouco acima, a uns 45 graus. Lente 50 mm, abertura f/2.8, a borda da tigela em foco. Luz de vela e luz de lâmpada quente de 2700 K pela esquerda. Fundo escuro. Paleta terrosa: laranja queimado, marrom e verde-oliva.
```

| Comum | De fotógrafo |
|---|---|
| ![comum](testes/C4-comum.jpg) | ![de fotógrafo](testes/C4-fotografo.jpg) |

**O que obedeceu:** Vapor subindo, vela, mesa rústica e paleta terrosa: obedeceu.

## Ambiente

### A1 · Rua à noite

**Comum:** `Foto de uma rua de cidade à noite.`

**De fotógrafo:**

```
Plano geral de uma rua estreita de paralelepípedos com sobrados antigos, na hora azul, logo depois do pôr do sol. Câmera baixa, contra-plongée leve, lente 24 mm, tudo em foco de perto a longe. Céu azul profundo, uns 9000 K, e janelas e postes com luz quente de 2700 K. Chão molhado refletindo as luzes. Uma pessoa caminhando ao longe, com rastro leve de movimento, velocidade de 1/15 s.
```

| Comum | De fotógrafo |
|---|---|
| ![comum](testes/A1-comum.jpg) | ![de fotógrafo](testes/A1-fotografo.jpg) |

**O que obedeceu:** Hora azul contra janelas laranja, chão molhado. O rastro da pessoa ao longe é quase imperceptível; a igreja no fim da rua não foi pedida.

### A2 · Cozinha de casa

**Comum:** `Foto de uma cozinha.`

**De fotógrafo:**

```
Plano geral de uma cozinha pequena de apartamento, a bancada e a janela inteiras no quadro. Câmera na altura dos olhos, lente 24 mm, abertura f/8, tudo em foco. Luz da manhã entrando pela janela, feixe de luz no chão. Plantas no parapeito. Luz do dia de 5500 K. Paleta de branco, verde e madeira clara.
```

| Comum | De fotógrafo |
|---|---|
| ![comum](testes/A2-comum.jpg) | ![de fotógrafo](testes/A2-fotografo.jpg) |

**O que obedeceu:** Cozinha inteira, janela, feixe de luz no chão, plantas: obedeceu.

### A3 · Montanha

**Comum:** `Foto de uma montanha.`

**De fotógrafo:**

```
Plano geral de uma serra com névoa entre os vales, ao nascer do sol. Lente 135 mm, as camadas de montanha comprimidas uma atrás da outra. Hora dourada, sol baixo pela direita. Paleta análoga de rosa, laranja e azul-acinzentado nas camadas mais distantes.
```

| Comum | De fotógrafo |
|---|---|
| ![comum](testes/A3-comum.jpg) | ![de fotógrafo](testes/A3-fotografo.jpg) |

**O que obedeceu:** Camadas de serra comprimidas com névoa e sol baixo: obedeceu.

### A4 · Café por dentro

**Comum:** `Foto de dentro de uma cafeteria.`

**De fotógrafo:**

```
Plano geral de uma cafeteria pequena vista da porta, balcão à esquerda e mesas à direita. Lente 35 mm, abertura f/5.6. Fim de tarde: luz quente de 3500 K entrando pela vitrine e lâmpadas amarelas de 2700 K acesas. Duas pessoas sentadas conversando ao fundo. Paleta terrosa com verde-escuro nas paredes.
```

| Comum | De fotógrafo |
|---|---|
| ![comum](testes/A4-comum.jpg) | ![de fotógrafo](testes/A4-fotografo.jpg) |

**O que obedeceu:** Balcão à esquerda, mesas à direita, duas pessoas ao fundo, luz quente: obedeceu.

## Ação

### X1 · Corredora

**Comum:** `Foto de uma mulher correndo.`

**De fotógrafo:**

```
Corredora em plano americano, dos joelhos para cima, correndo na beira da praia ao amanhecer. Câmera baixa em contra-plongée, lente 85 mm. Velocidade de 1/2000 s, gotas de água congeladas no ar na pisada. Hora dourada, contraluz recortando o corpo. Paleta de laranja e azul.
```

| Comum | De fotógrafo |
|---|---|
| ![comum](testes/X1-comum.jpg) | ![de fotógrafo](testes/X1-fotografo.jpg) |

**O que obedeceu:** Contraluz do amanhecer e gotas congeladas na pisada: obedeceu.

### X2 · Ciclista

**Comum:** `Foto de um ciclista na cidade.`

**De fotógrafo:**

```
Ciclista passando numa avenida, de lado, plano médio. Panning acompanhando o ciclista: ele nítido e o fundo em rastro horizontal, velocidade de 1/30 s. Lente 50 mm. Luz de fim de tarde, 3500 K. Paleta de amarelo, cinza e azul.
```

| Comum | De fotógrafo |
|---|---|
| ![comum](testes/X2-comum.jpg) | ![de fotógrafo](testes/X2-fotografo.jpg) |

**O que obedeceu:** Panning: ciclista nítido e fundo em rastro horizontal: obedeceu.

### X3 · Chef na cozinha

**Comum:** `Foto de um cozinheiro cozinhando.`

**De fotógrafo:**

```
Plano médio de um chef jogando legumes para o alto na frigideira, chamas baixas embaixo. Velocidade de 1/1000 s, os pedaços de legume parados no ar. Lente 35 mm, abertura f/2.8, fundo de cozinha desfocado. Luz dura de cima e o brilho laranja da chama de 1900 K no rosto. Paleta de laranja, aço e preto.
```

| Comum | De fotógrafo |
|---|---|
| ![comum](testes/X3-comum.jpg) | ![de fotógrafo](testes/X3-fotografo.jpg) |

**O que obedeceu:** Legumes parados no ar, chama embaixo, fundo desfocado: obedeceu.

### X4 · Criança pulando

**Comum:** `Foto de uma criança brincando.`

**De fotógrafo:**

```
Criança pulando numa poça de água no quintal, plano americano, câmera baixa na altura da poça. Velocidade de 1/2000 s, respingos congelados no ar. Lente 35 mm, abertura f/4. Dia nublado, luz suave e uniforme, 6500 K. Galochas amarelas. Paleta complementar de amarelo e azul-acinzentado.
```

| Comum | De fotógrafo |
|---|---|
| ![comum](testes/X4-comum.jpg) | ![de fotógrafo](testes/X4-fotografo.jpg) |

**O que obedeceu:** Respingos congelados, galochas amarelas, dia nublado: obedeceu.

## Refazer o teste

O mesmo script dos exemplos gera qualquer lista de prompts (precisa do Codex instalado e logado):

```
python3 ferramentas/gerar_exemplos.py meus-prompts.json minha-pasta/
```

O arquivo `meus-prompts.json` é um objeto `{"nome": "prompt", ...}`, como [`../exemplos/pares.json`](../exemplos/pares.json). Os 20 prompts deste banco, em formato de dados, estão em [`banco.json`](banco.json).
