#!/usr/bin/env python3
"""Gera index.html da análise cega a partir do catálogo de efeitos.

Uso (na pasta ferramentas/analise-efeitos/):
    python3 build.py

Lê ../../meta/banco-de-efeitos-talentos.csv e monta index.html com:
    src/shell.html  +  const EFFECTS = [...]  +  src/app.js

Nenhum dado de avaliação externa entra no arquivo gerado.
"""
from __future__ import annotations

import json
from pathlib import Path

import catalogo

HERE = Path(__file__).resolve().parent
SHELL = HERE / "src" / "shell.html"
APP_JS = HERE / "src" / "app.js"
OUT = HERE / "index.html"


def main() -> None:
    effects = catalogo.carregar_efeitos()
    if not effects:
        raise SystemExit("o catálogo está vazio")
    ids = [e["id"] for e in effects]
    if len(ids) != len(set(ids)):
        raise SystemExit("há IDs repetidos no catálogo")

    payload = json.dumps(effects, ensure_ascii=False, separators=(",", ":"))
    payload = payload.replace("</", "<\\/")

    html = (
        SHELL.read_text(encoding="utf-8")
        + "/* Catálogo original — dados puros, sem avaliação. */\n"
        + "const EFFECTS = "
        + payload
        + ";\n"
        + APP_JS.read_text(encoding="utf-8")
        + "</script>\n</body>\n</html>\n"
    )
    OUT.write_text(html, encoding="utf-8")
    print(f"{OUT}  ({len(effects)} efeitos, {OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
