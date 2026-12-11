# Kit Prompt de Fotógrafo

[![Kit Prompt de Fotógrafo](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-kit-prompt-fotografo/guia/)

**Peça a imagem como um fotógrafo pede: o plano, o ângulo, a lente, a luz e a cor. É isso que faz a imagem e o vídeo de IA pararem de parecer "de IA" e passarem a parecer foto de profissional.** Kit grátis do ARCKHÉ AI para quem cria conteúdo e não é fotógrafo: uma cola de bolso de câmera e luz em português comum, uma cola para transformar imagem em vídeo, uma para escrever sem negação, 20 prompts em duas versões e 3 pares antes e depois gerados de verdade.

🎬 Vídeo: https://www.youtube.com/watch?v=hiEUl891ICg

📖 Guia: https://linnoff88-dev.github.io/arckhe-kit-prompt-fotografo/guia/

🇧🇷 Português · [🇺🇸 English](README.en.md) · [🇪🇸 Español](README.es.md)

## O que é

Você quer que a sua imagem e o seu vídeo de IA pareçam foto de profissional, não "coisa de IA". Este kit gratuito do ARCKHÉ AI dá a linguagem que o fotógrafo usa (o plano, o ângulo, a lente, a luz e a cor), explicada em português comum, com um pedaço de prompt pronto para cada termo. Traz três colas (câmera e luz, imagem para vídeo, sem negação) e um banco de 20 prompts testados, cada um na versão comum e na de fotógrafo. Não precisa de câmera nem saber fotografia: basta o gerador de imagem que você já usa.

![Mesmo gerador, mesmo assunto: prompt comum à esquerda, prompt de fotógrafo à direita](exemplos/produto-antes-depois.jpg)

## Para quem é

Para quem faz post, anúncio, capa, vídeo curto ou página de produto com IA e sente que a imagem sai genérica. Não precisa ter câmera nem saber fotografia. Se você sabe escrever um pedido, consegue usar o kit.

## O que tem no kit

| Arquivo | Para que serve |
|---|---|
| [`cola/camera-e-luz.md`](cola/camera-e-luz.md) | a cola de bolso: planos, ângulos, lentes em mm, abertura, velocidade, Kelvin, horários de luz, esquemas de luz e paletas, cada termo em português comum e com um pedaço de prompt |
| [`cola/imagem-para-video.md`](cola/imagem-para-video.md) | como pedir movimento ao transformar imagem em vídeo: só o movimento, câmera primeiro, verbos precisos, gerar 2 a 3 vezes |
| [`cola/sem-negacao.md`](cola/sem-negacao.md) | por que "sem pessoas" pode trazer pessoas, o mais importante primeiro e 10 pares errado → certo |
| [`prompts/banco.md`](prompts/banco.md) | 20 prompts (retrato, produto, comida, ambiente, ação), cada um na versão comum e na de fotógrafo, com a imagem que cada um gerou no teste |
| [`exemplos/`](exemplos/README.md) | o caso medido: 3 pares antes e depois, com prompts, data, gerador e o que obedeceu e o que não obedeceu |
| [`ferramentas/gerar_exemplos.py`](ferramentas/gerar_exemplos.py) | o script que gerou os exemplos pelo Codex (assinatura), para você refazer o teste |

## A ideia, em uma linha

**Diga o que a câmera vê, de onde vê e com que luz.** Na ordem: o que é → plano e ângulo → lente e foco → luz (de onde, como, que cor) → paleta. Palavras de efeito ("incrível", "premium", "cinematográfico") não dizem nada disso.

```
Comum:     Foto de um pote de mel na mesa.
Fotógrafo: Plano de detalhe de um pote de vidro com mel e uma colher de madeira sobre uma mesa de madeira escura.
           Câmera um pouco acima, a uns 30 graus. Lente 50 mm, abertura f/2.8, só a frente do pote em foco.
           Contraluz de fim de tarde atrás do pote: a luz atravessa o mel e acende a cor âmbar.
           Luz quente, uns 3500 K. Fundo escuro e limpo. Paleta âmbar, marrom e preto.
```

## Como usar em 5 passos

1. **Baixe o kit.** Botão verde "Code" → "Download ZIP" no GitHub, ou `git clone https://github.com/linnoff88-dev/arckhe-kit-prompt-fotografo`.
2. **Escreva o pedido comum** que você já faria ("foto de um pote de mel").
3. **Passe pela cola.** Abra `cola/camera-e-luz.md` e escolha um item de cada bloco: plano, ângulo, lente, luz, cor. Monte na ordem da linha acima.
4. **Limpe o pedido.** Confira com `cola/sem-negacao.md`: troque "sem X" pelo que deve aparecer e ponha o assunto na primeira frase.
5. **Gere, olhe e corrija uma coisa por vez.** Se for virar vídeo, use a imagem aprovada e escreva só o movimento, com `cola/imagem-para-video.md`.

## O processo, do início ao fim

🧠 = você faz · ⚙️ = o script faz · 🤖 = o gerador de IA faz

| # | Passo | Comando ou onde | Quem |
|---|---|---|---|
| 1 | Baixar o kit | `git clone https://github.com/linnoff88-dev/arckhe-kit-prompt-fotografo` | 🧠 |
| 2 | Escrever o pedido comum e o objetivo da imagem | seu caderno ou bloco de notas | 🧠 |
| 3 | Escolher plano, ângulo, lente, luz e cor | `cola/camera-e-luz.md` | 🧠 |
| 4 | Partir de um modelo parecido, se quiser | `prompts/banco.md` | 🧠 |
| 5 | Tirar negações e pôr o assunto primeiro | `cola/sem-negacao.md` | 🧠 |
| 6 | Gerar a imagem | o gerador que você usa | 🤖 |
| 7 | Conferir o que obedeceu e mudar uma coisa por vez | compare com o pedido, item por item | 🧠 |
| 8 | Transformar em vídeo, se precisar | `cola/imagem-para-video.md` + o gerador de vídeo que você usa | 🧠 🤖 |
| 9 | Gerar 2 a 3 vídeos e escolher | o gerador de vídeo | 🤖 🧠 |
| 10 | (Opcional) Refazer o teste antes e depois | `python3 ferramentas/gerar_exemplos.py exemplos/pares.json minha-pasta/` (precisa do Codex logado) | ⚙️ 🤖 |

## O caso medido

Em 07/12/2026 geramos 3 pares no mesmo gerador (Codex `image_gen`, pela assinatura), mesmo formato, 1 tentativa cada, sem escolher a melhor: um **retrato**, um **produto** (pote de mel) e um **ambiente** (rua à noite). Nos 3, as palavras de câmera e luz mudaram de forma visível o plano, o foco, a direção da luz e a cor. Alguns detalhes foram atendidos só em parte (o triângulo de luz do esquema Rembrandt, o rastro de movimento de 1/15 s). Tudo, com os prompts e o que não obedeceu, em [`exemplos/README.md`](exemplos/README.md).

## O que o kit não faz

O gerador de imagem não tem lente nem fotômetro. "Lente 85 mm" ou "5000 K" **puxam a imagem para a aparência** que essas palavras costumam ter; não são uma simulação exata. **O resultado varia de um gerador para outro, e nem todo modelo obedece lente, abertura ou Kelvin do mesmo jeito.** O mesmo prompt também muda a cada geração. O kit dá a linguagem e o método para pedir e conferir; o gosto e a escolha final continuam sendo seus.

## Cursos e kits relacionados

Para aprofundar, de graça, no ARCKHÉ AI:

- **Prompting de Imagem · Pense como Diretor de Fotografia**, aulas 4 ("Escolha o assunto e o tamanho do plano"), 5 ("Descreva a luz e a superfície") e 6 ("Organize o quadro e a linguagem visual"): https://linnoff88-dev.github.io/arckhe-kit-prompt-fotografo/curso-prompting-imagem/
- **Kit Apareça no Google e no ChatGPT:** https://linnoff88-dev.github.io/arckhe-kit-prompt-fotografo/guia/
- **Kit Quanto Cobrar:** https://linnoff88-dev.github.io/arckhe-kit-prompt-fotografo/guia/
- **Desafio 30 Dias:** https://linnoff88-dev.github.io/arckhe-kit-prompt-fotografo/guia/
- **Kit Sem Aparecer:** https://linnoff88-dev.github.io/arckhe-kit-prompt-fotografo/guia/

Tudo aberto e gratuito em [arckhe](https://linnoff88-dev.github.io/arckhe-kit-prompt-fotografo).

## Licença

MIT, © 2026 ARCKHÉ AI. Use, adapte e compartilhe à vontade. Veja [LICENSE](LICENSE).
