# Cola: de imagem para vídeo

Quando você transforma uma imagem em vídeo, a cena **já está pronta**: quem é, onde está, a luz, as cores. O prompt de vídeo só precisa dizer **o que se mexe e como**. Repetir a descrição inteira da imagem confunde o gerador e ele tende a inventar coisa nova.

## As 5 regras

1. **Descreva só o movimento.** A imagem já mostra o resto.
   - Fraco: `Uma mulher de cabelo preto num café com luz quente e plantas no fundo, ela é bonita e sorri.`
   - Forte: `Câmera parada. A mulher levanta a xícara devagar e sorri para o lado.`
2. **Movimento de câmera no começo do prompt.** É a primeira decisão; se ficar no fim, o gerador costuma ignorar.
   - `Câmera se aproxima devagar do rosto, 10% em 5 segundos. ...`
3. **Reforce elementos que já existem na imagem.** Fale do vapor que já está lá, da cortina que já está lá, do cabelo que já está lá. Pedir algo que não existe na imagem faz o gerador inventar e a cena muda.
   - `O vapor que sai da caneca sobe e se desfaz. A cortina atrás balança de leve.`
4. **Use verbos de ação precisos.** "Se mexe" e "ganha vida" não dizem nada. Diga o verbo e a direção.
   - Vagos: se mexe, anima, ganha vida, fica dinâmico.
   - Precisos: sobe, desce, gira para a esquerda, escorre, pisca, vira a cabeça para a câmera, caminha em direção ao fundo, as folhas balançam com o vento.
5. **Gere 2 ou 3 vezes e escolha.** O mesmo prompt dá resultados diferentes a cada vez. Gere de 2 a 3, escolha o melhor e só então mude o prompt, uma coisa por vez.

## Movimentos de câmera, em língua de gente

Um movimento por clipe, num sentido só, com número. Aproximar e depois afastar a mesma imagem parece tela tremendo; evite.

| Movimento | O que é | Como pedir |
|---|---|---|
| Câmera parada | nada se mexe na câmera, só a cena | `Câmera parada.` |
| Aproximar (push in) | a câmera chega mais perto | `Câmera se aproxima devagar, 10% em 5 segundos.` |
| Afastar (pull back) | a câmera se afasta e mostra mais do lugar | `Câmera se afasta devagar e revela a sala inteira, em 6 segundos.` |
| Panorâmica (pan) | a câmera gira para o lado, no lugar | `Câmera gira devagar da esquerda para a direita, acompanhando a rua, em 6 segundos.` |
| Inclinar (tilt) | a câmera olha para cima ou para baixo | `Câmera inclina de baixo para cima, dos pés até o rosto, em 4 segundos.` |
| Travelling lateral | a câmera anda de lado, paralela à cena | `Câmera desliza para a direita ao lado da mesa, em 5 segundos.` |
| Órbita | a câmera dá a volta no assunto | `Câmera dá meia volta em torno do produto, da frente para o lado, em 6 segundos.` |
| Acompanhar | a câmera segue quem anda | `Câmera acompanha a ciclista pela lateral, mesma velocidade, por 5 segundos.` |

## Modelo de prompt

```
[movimento de câmera com direção e tempo]. [o que o assunto faz, com verbo preciso].
[um ou dois elementos que já existem na imagem e como se mexem]. [ritmo: devagar, suave, rápido].
```

Exemplo, a partir de uma foto de um pote de mel na mesa:

```
Câmera se aproxima devagar do pote, 8% em 5 segundos. A colher levanta e o mel escorre em fio de volta para o pote.
A luz de trás continua atravessando o mel. Movimento lento e suave.
```

## Quando sai errado

| O que aconteceu | O que mudar no prompt |
|---|---|
| O rosto mudou de pessoa | menos movimento de cabeça; câmera parada; ação pequena |
| Apareceu coisa nova na cena | tire do prompt tudo que não está na imagem |
| A câmera não se mexeu | mova o movimento de câmera para a primeira frase |
| Ficou tudo se mexendo ao mesmo tempo | escolha um movimento de câmera e uma ação só |
| Movimento rápido demais | diga o tempo: "em 6 segundos", "bem devagar" |

Nem todo gerador de vídeo entende os mesmos termos. Se um termo em português não funcionar, teste o nome em inglês entre parênteses: `câmera se aproxima (push in)`.
