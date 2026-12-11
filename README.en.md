# Photographer Prompt Kit

[![Photographer Prompt Kit](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-kit-prompt-fotografo/guia/en/)

**Ask for the image the way a photographer does: the shot, the angle, the lens, the light and the color. That's what makes AI images and video stop looking "AI-made" and start looking like professional photography.** A free ARCKHÉ AI kit for content creators who aren't photographers: a pocket cheat sheet for camera and light in plain language, a cheat sheet for turning images into video, one for writing without negation, 20 prompts in two versions and 3 real before-and-after pairs.

🎬 Video: https://www.youtube.com/watch?v=hiEUl891ICg

📖 Guide: https://linnoff88-dev.github.io/arckhe-kit-prompt-fotografo/guia/en/

[🇧🇷 Português](README.md) · 🇺🇸 English · [🇪🇸 Español](README.es.md)

## What it is

You want your AI images and videos to look like a professional's photos, not "AI stuff." This free ARCKHÉ AI kit gives you the language photographers use (shot, angle, lens, light, and color), explained in plain language (the kit files are in Portuguese), with a ready-to-use prompt snippet for each term. It includes three cheat sheets (camera and light, image to video, no negation) and a bank of 20 tested prompts, each in a regular version and a photographer's version. You don't need a camera or any photography knowledge: all you need is the image generator you already use.

![Same generator, same subject: basic prompt on the left, photographer prompt on the right](exemplos/produto-antes-depois.jpg)

## Who it's for

For anyone who makes posts, ads, covers, short videos or product pages with AI and feels the images come out generic. You don't need a camera or any photography knowledge. If you can write a request, you can use the kit.

## What's in the kit

| File | What it's for |
|---|---|
| [`cola/camera-e-luz.md`](cola/camera-e-luz.md) | the pocket cheat sheet: shots, angles, lenses in mm, aperture, shutter speed, Kelvin, times of day for light, lighting setups and palettes, each term in plain language with a prompt snippet |
| [`cola/imagem-para-video.md`](cola/imagem-para-video.md) | how to ask for motion when turning an image into video: only the motion, camera first, precise verbs, generate 2 to 3 times |
| [`cola/sem-negacao.md`](cola/sem-negacao.md) | why "no people" can bring in people, the most important thing first, and 10 wrong → right pairs |
| [`prompts/banco.md`](prompts/banco.md) | 20 prompts (portrait, product, food, setting, action), each in a basic and a photographer version, with the image each one generated in the test |
| [`exemplos/`](exemplos/README.md) | the measured case: 3 before-and-after pairs, with prompts, date, generator, and what was followed and what wasn't |
| [`ferramentas/gerar_exemplos.py`](ferramentas/gerar_exemplos.py) | the script that generated the examples through Codex (subscription), so you can rerun the test |

## The idea, in one line

**Say what the camera sees, where it sees it from, and with what light.** In order: what it is → shot and angle → lens and focus → light (from where, how, what color) → palette. Buzzwords ("amazing", "premium", "cinematic") say none of that.

```
Basic:        Photo of a jar of honey on the table.
Photographer: Detail shot of a glass jar of honey and a wooden spoon on a dark wooden table.
              Camera slightly above, at about 30 degrees. 50 mm lens, f/2.8 aperture, only the front of the jar in focus.
              Late-afternoon backlight behind the jar: the light passes through the honey and lights up the amber color.
              Warm light, around 3500 K. Dark, clean background. Amber, brown and black palette.
```

## How to use it in 5 steps

1. **Download the kit.** Green "Code" button → "Download ZIP" on GitHub, or `git clone https://github.com/linnoff88-dev/arckhe-kit-prompt-fotografo`.
2. **Write the basic request** you'd normally write ("photo of a jar of honey").
3. **Run it through the cheat sheet.** Open `cola/camera-e-luz.md` and pick one item from each block: shot, angle, lens, light, color. Assemble them in the order of the line above.
4. **Clean up the request.** Check it against `cola/sem-negacao.md`: replace "no X" with what should appear, and put the subject in the first sentence.
5. **Generate, look, and fix one thing at a time.** If it's going to become a video, use the approved image and write only the motion, with `cola/imagem-para-video.md`.

## The process, start to finish

🧠 = you do it · ⚙️ = the script does it · 🤖 = the AI generator does it

| # | Step | Command or where | Who |
|---|---|---|---|
| 1 | Download the kit | `git clone https://github.com/linnoff88-dev/arckhe-kit-prompt-fotografo` | 🧠 |
| 2 | Write the basic request and the goal of the image | your notebook or notes app | 🧠 |
| 3 | Choose shot, angle, lens, light and color | `cola/camera-e-luz.md` | 🧠 |
| 4 | Start from a similar template, if you like | `prompts/banco.md` | 🧠 |
| 5 | Remove negations and put the subject first | `cola/sem-negacao.md` | 🧠 |
| 6 | Generate the image | the generator you use | 🤖 |
| 7 | Check what was followed and change one thing at a time | compare with the request, item by item | 🧠 |
| 8 | Turn it into video, if needed | `cola/imagem-para-video.md` + the video generator you use | 🧠 🤖 |
| 9 | Generate 2 to 3 videos and pick one | the video generator | 🤖 🧠 |
| 10 | (Optional) Rerun the before-and-after test | `python3 ferramentas/gerar_exemplos.py exemplos/pares.json minha-pasta/` (requires being logged in to Codex) | ⚙️ 🤖 |

## The measured case

On December 7, 2026 we generated 3 pairs with the same generator (Codex `image_gen`, via subscription), same format, 1 attempt each, without picking the best: a **portrait**, a **product** (jar of honey) and a **setting** (street at night). In all 3, the camera and lighting words visibly changed the shot, the focus, the direction of the light and the color. Some details were only partly followed (the triangle of light in Rembrandt lighting, the motion trail at 1/15 s). Everything, with the prompts and what wasn't followed, is in [`exemplos/README.md`](exemplos/README.md).

## What the kit doesn't do

An image generator has no lens and no light meter. "85 mm lens" or "5000 K" **pull the image toward the look** those words usually have; they aren't an exact simulation. **Results vary from one generator to another, and not every model follows lens, aperture or Kelvin the same way.** The same prompt also changes with every generation. The kit gives you the language and the method to ask and to check; taste and the final choice are still yours.

## Related courses and kits

To go deeper, for free, at ARCKHÉ AI:

- **Image Prompting · Think Like a Director of Photography**, lessons 4 ("Choose the subject and the shot size"), 5 ("Describe the light and the surface") and 6 ("Organize the frame and the visual language"): https://linnoff88-dev.github.io/arckhe-kit-prompt-fotografo/curso-prompting-imagem/
- **Show Up on Google and ChatGPT Kit:** https://linnoff88-dev.github.io/arckhe-kit-prompt-fotografo/guia/
- **How Much to Charge Kit:** https://linnoff88-dev.github.io/arckhe-kit-prompt-fotografo/guia/
- **30-Day Challenge:** https://linnoff88-dev.github.io/arckhe-kit-prompt-fotografo/guia/
- **Faceless Content Kit:** https://linnoff88-dev.github.io/arckhe-kit-prompt-fotografo/guia/

All open and free at [arckhe](https://linnoff88-dev.github.io/arckhe-kit-prompt-fotografo).

## License

MIT, © 2026 ARCKHÉ AI. Use, adapt and share freely. See [LICENSE](LICENSE).
