# Cola: escreva o que você quer ver

O gerador de imagem lê palavras e procura o que elas costumam mostrar. Quando você escreve "**sem** pessoas" ou "**não** quero carro", a palavra "pessoas" e a palavra "carro" entraram no pedido, e muitas vezes elas aparecem na imagem. É como dizer a alguém "não pense num elefante".

**A saída é simples: descreva o que deve aparecer no lugar.** "Rua vazia" em vez de "rua sem pessoas".

Um limite curto e concreto no fim do prompt às vezes funciona ("sem texto na imagem", "esmalte fosco, sem rachaduras"), e o curso Prompting de Imagem usa esse tipo de limite. O problema é quando a negação vira o centro do pedido ou se repete. Então: **primeiro diga o que você quer ver; se ainda precisar, um limite curto no fim; depois gere e confira.** Se a sua ferramenta tem um campo próprio para o que excluir (às vezes chamado de "negative prompt"), o que você não quer vai lá, não no texto principal.

## Duas regras

1. **Troque a negação pelo que você quer ver.** O gerador desenha coisas, não ausências.
2. **O mais importante vem primeiro.** O começo do prompt pesa mais. Assunto e plano no início; detalhes de cor e acabamento no fim.

## 10 pares: errado → certo

| # | Errado | Certo |
|---|---|---|
| 1 | `praia sem pessoas` | `praia vazia ao amanhecer, areia lisa e intocada` |
| 2 | `sem fundo bagunçado` | `fundo liso cinza-claro` |
| 3 | `não quero que pareça desenho` | `fotografia realista, textura de pele natural` |
| 4 | `rosto sem maquiagem pesada` | `rosto com pele natural, sardas visíveis, maquiagem leve` |
| 5 | `sem luz dura` | `luz suave de janela, sombras com transição gradual` |
| 6 | `sala sem móveis` | `sala vazia com piso de madeira e paredes brancas` |
| 7 | `produto sem reflexo` | `produto de acabamento fosco, luz difusa` |
| 8 | `não deixe a imagem escura` | `cena clara e bem iluminada, luz do dia` |
| 9 | `sem cores fortes` | `paleta pastel: creme, rosa claro e menta` |
| 10 | `cachorro, não pode estar deitado` | `cachorro em pé, olhando para a câmera` |

## O mais importante primeiro: antes e depois

Antes (o assunto aparece só no fim):
```
Luz quente, fundo desfocado, cores terrosas, estilo de revista, uma ceramista trabalhando no torno.
```

Depois (assunto e plano no começo):
```
Plano médio de uma ceramista trabalhando no torno, mãos sujas de barro.
Lente 50 mm, fundo desfocado. Luz quente de janela pela esquerda. Paleta terrosa.
```

## Confira em 10 segundos

Antes de gerar, leia o prompt e pergunte:
- Tem "sem", "não", "nada de", "evite" no meio do pedido? Troque pelo que deve aparecer.
- A primeira frase diz **o que é** e **qual plano**? Se não, reordene.
