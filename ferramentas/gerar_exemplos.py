#!/usr/bin/env python3
"""Gera as imagens dos exemplos pelo Codex image_gen (assinatura do Codex, sem API).

Uso: python3 ferramentas/gerar_exemplos.py exemplos/pares.json exemplos/ [pasta-de-trabalho]

Cada prompt vai para o gerador palavra por palavra, com o MESMO envelope curto para os dois lados do par
(mesmo formato, nada de estilo extra). Grava <saida>/<nome>.png e <saida>/<nome>.enviado.txt (o texto que o
Codex disse ter enviado ao gerador). Pula o que já existe. Primeira imagem de cada prompt, sem escolher a melhor.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ENVELOPE = ("Use a ferramenta de geração de imagem (image_gen) para criar UMA imagem horizontal 3:2 (1536x1024). "
            "Passe ao gerador exatamente o pedido abaixo, palavra por palavra, sem acrescentar estilo, adjetivo "
            "nem instrução. Salve o arquivo final como ./arte.png neste diretório e responda só com o texto exato "
            "que você enviou ao gerador.\n\nPedido: {prompt}")
ENV = {**os.environ, "PATH": f"{Path.home()}/.npm-global/bin:{os.environ.get('PATH', '')}"}


def gera(saida: Path, trabalho: Path, nome: str, prompt: str):
    out = saida / f"{nome}.png"
    if out.exists():
        return nome, "já existe", 0
    d = trabalho / nome
    d.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    try:
        r = subprocess.run(["codex", "exec", "--skip-git-repo-check", "--dangerously-bypass-approvals-and-sandbox",
                            "--output-last-message", str(d / "resposta.txt"), "-"],
                           input=ENVELOPE.format(prompt=prompt), cwd=d, capture_output=True, text=True,
                           timeout=1500, env=ENV)
    except subprocess.TimeoutExpired:
        return nome, "FALHOU (25 min sem imagem)", time.time() - t0
    seg = time.time() - t0
    (d / "log.txt").write_text((r.stdout or "") + "\n---\n" + (r.stderr or ""))
    if (d / "arte.png").exists():
        shutil.move(str(d / "arte.png"), out)
        resp = d / "resposta.txt"
        (saida / f"{nome}.enviado.txt").write_text(resp.read_text() if resp.exists() else "(sem resposta)\n")
        return nome, "OK", seg
    return nome, "FALHOU " + (r.stderr or r.stdout)[-300:].replace("\n", " "), seg


def main():
    pares = json.loads(Path(sys.argv[1]).read_text())
    saida = Path(sys.argv[2])
    saida.mkdir(parents=True, exist_ok=True)
    trabalho = Path(sys.argv[3]) if len(sys.argv) > 3 else Path(tempfile.mkdtemp(prefix="kit-foto-"))
    with ThreadPoolExecutor(3) as ex:
        for nome, st, seg in ex.map(lambda kv: gera(saida, trabalho, *kv), pares.items()):
            print(f"{nome}: {st} ({seg:.0f} s)", flush=True)


if __name__ == "__main__":
    main()
