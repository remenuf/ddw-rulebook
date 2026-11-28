"""Catálogo de efeitos e geração do CSV/JSON de avaliação.

Compartilhado por build.py (embute o catálogo no HTML) e app.py
(reescreve o CSV ao vivo a cada mudança de estado).
"""
from __future__ import annotations

import csv
import io
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
CATALOGO = RAIZ / "meta" / "banco-de-efeitos-talentos.csv"

# coluna do CSV do catálogo -> chave usada no app
CAMPOS = [
    ("ID", "id"),
    ("Efeito", "nome"),
    ("Família", "familia"),
    ("Tipo", "tipo"),
    ("Gatilho", "gatilho"),
    ("Alvo/Escala", "alvo"),
    ("Custo Base", "custo"),
    ("Duração", "duracao"),
    ("Mecânica Base", "mecanica"),
    ("Variáveis de Nível", "escala"),
    ("Sinergias/Conflitos", "sinergias"),
    ("Categorias Compatíveis", "categorias"),
    ("Exemplo de Talento", "exemplo"),
]

CABECALHO = ["ID", "Efeito", "Familia", "Tipo", "Avaliacao", "Nota"]

_cache: dict[str, object] = {"mtime": None, "efeitos": []}


def carregar_efeitos() -> list[dict[str, str]]:
    """Lê o catálogo; recarrega sozinho se o arquivo mudar no disco."""
    try:
        mtime = CATALOGO.stat().st_mtime
    except OSError:
        return list(_cache["efeitos"])  # type: ignore[arg-type]

    if _cache["mtime"] == mtime:
        return list(_cache["efeitos"])  # type: ignore[arg-type]

    with CATALOGO.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    efeitos = [
        {chave: (linha.get(coluna) or "").strip() for coluna, chave in CAMPOS}
        for linha in rows
    ]
    _cache["mtime"] = mtime
    _cache["efeitos"] = efeitos
    return list(efeitos)


def _rating(valor: object) -> str:
    """Aceita o formato novo ('1') e o antigo por lente ({bal,fun,opt,con})."""
    if isinstance(valor, dict):
        for chave in ("con", "bal", "fun", "opt"):
            v = valor.get(chave)
            if v in ("1", "2", "3"):
                return v
        return ""
    return valor if valor in ("1", "2", "3") else ""


def _nota(valor: object) -> str:
    if isinstance(valor, dict):
        partes = []
        for chave in ("con", "bal", "fun", "opt"):
            v = valor.get(chave)
            if isinstance(v, str) and v.strip():
                partes.append(v.strip())
        return "\n\n".join(partes)
    return valor if isinstance(valor, str) else ""


def _mapas(estado: dict) -> tuple[dict, dict]:
    ratings = estado.get("ratings") if isinstance(estado.get("ratings"), dict) else {}
    notes = estado.get("notes") if isinstance(estado.get("notes"), dict) else {}
    return ratings, notes


def gerar_csv(estado: dict) -> str:
    """Monta o CSV completo (100 linhas) a partir do estado atual."""
    ratings, notes = _mapas(estado)

    buf = io.StringIO()
    writer = csv.writer(buf, quoting=csv.QUOTE_ALL, lineterminator="\r\n")
    writer.writerow(CABECALHO)

    for efeito in carregar_efeitos():
        writer.writerow([
            efeito["id"], efeito["nome"], efeito["familia"], efeito["tipo"],
            _rating(ratings.get(efeito["id"])),
            _nota(notes.get(efeito["id"])),
        ])

    # BOM para o Excel abrir os acentos corretamente
    return "\ufeff" + buf.getvalue()


def montar_json(estado: dict) -> dict:
    """Versão JSON da avaliação, indexada por ID e legível por máquina."""
    ratings, notes = _mapas(estado)

    efeitos = [
        {
            "id": efeito["id"],
            "nome": efeito["nome"],
            "familia": efeito["familia"],
            "tipo": efeito["tipo"],
            "avaliacao": _rating(ratings.get(efeito["id"])),
            "nota": _nota(notes.get(efeito["id"])),
        }
        for efeito in carregar_efeitos()
    ]

    return {
        "geradoEm": estado.get("updatedAt"),
        "total": len(efeitos),
        "efeitos": efeitos,
    }
