# Kit Prompt de Fotógrafo

[![Kit Prompt de Fotógrafo](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-kit-prompt-fotografo/guia/es/)

**Pide la imagen como la pide un fotógrafo: el plano, el ángulo, el lente, la luz y el color. Eso es lo que hace que la imagen y el video de IA dejen de parecer "de IA" y empiecen a parecer foto de profesional.** Kit gratuito de ARCKHÉ AI para quien crea contenido y no es fotógrafo: una chuleta de bolsillo de cámara y luz en lenguaje sencillo (en portugués), una chuleta para convertir imagen en video, una para escribir sin negaciones, 20 prompts en dos versiones y 3 pares de antes y después generados de verdad.

🎬 Video: https://www.youtube.com/watch?v=hiEUl891ICg

📖 Guía: https://linnoff88-dev.github.io/arckhe-kit-prompt-fotografo/guia/es/

[🇧🇷 Português](README.md) · [🇺🇸 English](README.en.md) · 🇪🇸 Español

## Qué es

Quieres que tus imágenes y videos de IA parezcan fotos de profesional, no "cosa de IA". Este kit gratuito de ARCKHÉ AI te da el lenguaje que usa el fotógrafo (el plano, el ángulo, el lente, la luz y el color), explicado en lenguaje sencillo (los archivos del kit están en portugués), con un fragmento de prompt listo para cada término. Incluye tres guías rápidas (cámara y luz, imagen a video, sin negación) y un banco de 20 prompts probados, cada uno en versión común y en versión de fotógrafo. No necesitas cámara ni saber de fotografía: basta con el generador de imágenes que ya usas.

![Mismo generador, mismo tema: prompt común a la izquierda, prompt de fotógrafo a la derecha](exemplos/produto-antes-depois.jpg)

## Para quién es

Para quien hace publicaciones, anuncios, portadas, videos cortos o páginas de producto con IA y siente que la imagen sale genérica. No necesitas tener cámara ni saber de fotografía. Si sabes escribir un pedido, puedes usar el kit.

## Qué incluye el kit

| Archivo | Para qué sirve |
|---|---|
| [`cola/camera-e-luz.md`](cola/camera-e-luz.md) | la chuleta de bolsillo: planos, ángulos, lentes en mm, apertura, velocidad, Kelvin, horarios de luz, esquemas de iluminación y paletas, cada término en lenguaje sencillo y con un fragmento de prompt |
| [`cola/imagem-para-video.md`](cola/imagem-para-video.md) | cómo pedir movimiento al convertir imagen en video: solo el movimiento, la cámara primero, verbos precisos, generar 2 a 3 veces |
| [`cola/sem-negacao.md`](cola/sem-negacao.md) | por qué "sin personas" puede traer personas, lo más importante primero y 10 pares incorrecto → correcto |
| [`prompts/banco.md`](prompts/banco.md) | 20 prompts (retrato, producto, comida, ambiente, acción), cada uno en la versión común y en la de fotógrafo, con la imagen que generó cada uno en la prueba |
| [`exemplos/`](exemplos/README.md) | el caso medido: 3 pares de antes y después, con prompts, fecha, generador y lo que se cumplió y lo que no |
| [`ferramentas/gerar_exemplos.py`](ferramentas/gerar_exemplos.py) | el script que generó los ejemplos con Codex (suscripción), para que repitas la prueba |

## La idea, en una línea

**Di qué ve la cámara, desde dónde lo ve y con qué luz.** En orden: qué es → plano y ángulo → lente y foco → luz (de dónde, cómo, de qué color) → paleta. Las palabras de efecto ("increíble", "premium", "cinematográfico") no dicen nada de eso.

```
Común:     Foto de un frasco de miel sobre la mesa.
Fotógrafo: Plano detalle de un frasco de vidrio con miel y una cuchara de madera sobre una mesa de madera oscura.
           Cámara un poco por encima, a unos 30 grados. Lente de 50 mm, apertura f/2.8, solo el frente del frasco en foco.
           Contraluz de final de la tarde detrás del frasco: la luz atraviesa la miel y enciende el color ámbar.
           Luz cálida, unos 3500 K. Fondo oscuro y limpio. Paleta ámbar, marrón y negro.
```

## Cómo usarlo en 5 pasos

1. **Descarga el kit.** Botón verde "Code" → "Download ZIP" en GitHub, o `git clone https://github.com/linnoff88-dev/arckhe-kit-prompt-fotografo`.
2. **Escribe el pedido común** que ya harías ("foto de un frasco de miel").
3. **Pásalo por la chuleta.** Abre `cola/camera-e-luz.md` y elige un elemento de cada bloque: plano, ángulo, lente, luz, color. Ármalo en el orden de la línea de arriba.
4. **Limpia el pedido.** Revísalo con `cola/sem-negacao.md`: cambia "sin X" por lo que debe aparecer y pon el tema en la primera frase.
5. **Genera, mira y corrige una cosa a la vez.** Si se va a convertir en video, usa la imagen aprobada y escribe solo el movimiento, con `cola/imagem-para-video.md`.

## El proceso, de principio a fin

🧠 = lo haces tú · ⚙️ = lo hace el script · 🤖 = lo hace el generador de IA

| # | Paso | Comando o dónde | Quién |
|---|---|---|---|
| 1 | Descargar el kit | `git clone https://github.com/linnoff88-dev/arckhe-kit-prompt-fotografo` | 🧠 |
| 2 | Escribir el pedido común y el objetivo de la imagen | tu cuaderno o bloc de notas | 🧠 |
| 3 | Elegir plano, ángulo, lente, luz y color | `cola/camera-e-luz.md` | 🧠 |
| 4 | Partir de un modelo parecido, si quieres | `prompts/banco.md` | 🧠 |
| 5 | Quitar negaciones y poner el tema primero | `cola/sem-negacao.md` | 🧠 |
| 6 | Generar la imagen | el generador que uses | 🤖 |
| 7 | Revisar qué se cumplió y cambiar una cosa a la vez | compara con el pedido, punto por punto | 🧠 |
| 8 | Convertir en video, si hace falta | `cola/imagem-para-video.md` + el generador de video que uses | 🧠 🤖 |
| 9 | Generar 2 a 3 videos y elegir | el generador de video | 🤖 🧠 |
| 10 | (Opcional) Repetir la prueba de antes y después | `python3 ferramentas/gerar_exemplos.py exemplos/pares.json minha-pasta/` (requiere Codex con sesión iniciada) | ⚙️ 🤖 |

## El caso medido

El 07/12/2026 generamos 3 pares en el mismo generador (Codex `image_gen`, con la suscripción), mismo formato, 1 intento cada uno, sin elegir el mejor: un **retrato**, un **producto** (frasco de miel) y un **ambiente** (calle de noche). En los 3, las palabras de cámara y luz cambiaron de forma visible el plano, el foco, la dirección de la luz y el color. Algunos detalles se cumplieron solo en parte (el triángulo de luz de la iluminación Rembrandt, la estela de movimiento de 1/15 s). Todo, con los prompts y lo que no se cumplió, en [`exemplos/README.md`](exemplos/README.md).

## Lo que el kit no hace

El generador de imágenes no tiene lente ni fotómetro. "Lente de 85 mm" o "5000 K" **acercan la imagen al aspecto** que esas palabras suelen tener; no son una simulación exacta. **El resultado varía de un generador a otro, y no todos los modelos respetan el lente, la apertura o los Kelvin de la misma manera.** El mismo prompt también cambia en cada generación. El kit te da el lenguaje y el método para pedir y revisar; el gusto y la elección final siguen siendo tuyos.

## Cursos y kits relacionados

Para profundizar, gratis, en ARCKHÉ AI:

- **Prompting de Imagen · Piensa como Director de Fotografía**, clases 4 ("Elige el tema y el tamaño del plano"), 5 ("Describe la luz y la superficie") y 6 ("Organiza el encuadre y el lenguaje visual"): https://linnoff88-dev.github.io/arckhe-kit-prompt-fotografo/curso-prompting-imagem/
- **Kit Aparece en Google y en ChatGPT:** https://linnoff88-dev.github.io/arckhe-kit-prompt-fotografo/guia/
- **Kit Cuánto Cobrar:** https://linnoff88-dev.github.io/arckhe-kit-prompt-fotografo/guia/
- **Desafío 30 Días:** https://linnoff88-dev.github.io/arckhe-kit-prompt-fotografo/guia/
- **Kit Sin Aparecer:** https://linnoff88-dev.github.io/arckhe-kit-prompt-fotografo/guia/

Todo abierto y gratuito en [arckhe](https://linnoff88-dev.github.io/arckhe-kit-prompt-fotografo).

## Licencia

MIT, © 2026 ARCKHÉ AI. Usa, adapta y comparte libremente. Consulta [LICENSE](LICENSE).
