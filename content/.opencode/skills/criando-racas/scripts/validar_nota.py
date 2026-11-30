#!/usr/bin/env python3
"""Validador estrutural de notas de raça — DDW 2ª Edição.

Uso:
    python3 scripts/validar_nota.py racas/Oni.md
    python3 scripts/validar_nota.py racas/*.md

Sai com código 1 se houver erro; avisos não bloqueiam.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

REQUIRED_SECTIONS = ["Habilidades", "Dificuldade", "Talentos", "Notas relacionadas"]
OPTIONAL_SECTIONS = ["Linhagens"]
ATTRIBUTES = ["Causalidade", "Arcanismo", "Proeza Marcial", "Fé", "Genialidade"]

CARD_RE = re.compile(r"^>\s*\[!note\]-\s*(.+?)\s*$")
FIELD_RES = {
    "Habilidades Base": re.compile(r"\*\*Habilidades Base:\*\*"),
    "Efeito": re.compile(r"\*\*Efeito:\*\*"),
    "Mecânica": re.compile(r"\*\*Mecânica:\*\*"),
}


@dataclass
class Issue:
    level: str  # "ERRO" | "AVISO"
    code: str
    line: int
    message: str


def add(issues: list[Issue], level: str, code: str, line: int, message: str) -> None:
    issues.append(Issue(level, code, line, message))


def clean_cell(cell: str) -> str:
    cell = cell.strip()
    cell = re.sub(r"^\*\*(.*)\*\*$", r"\1", cell)
    cell = cell.strip("*_` ")
    return cell.strip()


def parse_frontmatter(lines: list[str]) -> tuple[dict, int]:
    """Retorna (campos, índice 0-based da primeira linha do corpo)."""
    if not lines or lines[0].strip() != "---":
        return {}, 0
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return {}, 0

    fields: dict = {}
    key = None
    for raw in lines[1:end]:
        if not raw.strip():
            continue
        stripped = raw.lstrip()
        if stripped.startswith("- ") and key:
            fields.setdefault(key, [])
            if isinstance(fields[key], list):
                fields[key].append(stripped[2:].strip().strip("\"'"))
            continue
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", raw)
        if match:
            key = match.group(1)
            value = match.group(2).strip().strip("\"'")
            if value:
                if key in {"tags", "aliases"} and value.startswith("[") and value.endswith("]"):
                    fields[key] = [v.strip().strip("\"'") for v in value[1:-1].split(",") if v.strip()]
                else:
                    fields[key] = value
            else:
                fields[key] = [] if key in {"tags", "aliases"} else ""
    return fields, end + 1


def split_sections(lines: list[str], offset: int) -> list[tuple[str, int, list[tuple[int, str]]]]:
    """Lista (título, linha absoluta 1-based, conteúdo) das seções de nível 2."""
    heads: list[tuple[int, str]] = []
    for i, line in enumerate(lines):
        match = re.match(r"^##\s+(.+?)\s*$", line)
        if match and not line.startswith("###"):
            heads.append((i, match.group(1).strip()))

    sections = []
    for pos, (idx, title) in enumerate(heads):
        end = heads[pos + 1][0] if pos + 1 < len(heads) else len(lines)
        content = [(offset + j + 1, lines[j]) for j in range(idx + 1, end)]
        sections.append((title, offset + idx + 1, content))
    return sections


def find_section(sections, name: str):
    for title, line, content in sections:
        if title.lower() == name.lower():
            return title, line, content
    return None


def parse_tables(content: list[tuple[int, str]]) -> list[list[tuple[int, list[str]]]]:
    tables = []
    current = []
    for line_no, line in content:
        if line.strip().startswith("|"):
            cells = [clean_cell(c) for c in line.strip().strip("|").split("|")]
            current.append((line_no, cells))
        elif current:
            tables.append(current)
            current = []
    if current:
        tables.append(current)
    return tables


def is_separator(cells: list[str]) -> bool:
    return all(re.fullmatch(r":?-{2,}:?", c.replace(" ", "")) for c in cells if c) and any(cells)


def table_rows(table):
    if not table:
        return []
    rows = [row for row in table if not is_separator(row[1])]
    return rows[1:] if rows else []


def card_blocks(lines: list[str], offset: int) -> list[tuple[str, int, str]]:
    """Extrai cards '> [!note]- Nome', com linha 1-based e texto sem o prefixo '>'."""
    cards = []
    i = 0
    while i < len(lines):
        match = CARD_RE.match(lines[i])
        if not match:
            i += 1
            continue
        title = match.group(1).strip()
        start = i
        block = [lines[i]]
        i += 1
        while i < len(lines):
            line = lines[i]
            if line.startswith(">"):
                block.append(line)
                i += 1
                continue
            break
        text = "\n".join(re.sub(r"^>\s?", "", b) for b in block)
        cards.append((title, offset + start + 1, text))
    return cards


def validate(path: Path) -> list[Issue]:
    issues: list[Issue] = []
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        add(issues, "ERRO", "P00", 0, f"não foi possível ler o arquivo: {exc}")
        return issues

    lines = text.splitlines()
    fields, body_start = parse_frontmatter(lines)

    if not fields:
        add(issues, "ERRO", "P01", 1, "frontmatter ausente ou não fechado com '---'")
    else:
        if not fields.get("title"):
            add(issues, "ERRO", "P02", 1, "frontmatter sem 'title'")
        if fields.get("type") != "raça":
            add(issues, "ERRO", "P03", 1, f"frontmatter: 'type' deve ser 'raça' (encontrado {fields.get('type')!r})")
        status = fields.get("status")
        if status not in {"rascunho", "ativo"}:
            add(issues, "AVISO", "P04", 1, f"frontmatter: 'status' incomum ({status!r}); use 'rascunho' ou 'ativo'")
        tags = fields.get("tags") or []
        if not isinstance(tags, list):
            tags = [tags]
        for expected in ("ddw", "raça"):
            if expected not in tags:
                add(issues, "AVISO", "P05", 1, f"frontmatter: 'tags' não inclui {expected!r}")

    body = lines[body_start:]
    sections = split_sections(body, body_start)

    # H1
    h1 = None
    for i, line in enumerate(body):
        match = re.match(r"^#\s+(.+?)\s*$", line)
        if match and not line.startswith("##"):
            h1 = match.group(1).strip()
            break
    if not h1:
        add(issues, "ERRO", "P06", body_start + 1, "falta o título H1 da raça")
    elif fields.get("title") and h1 != fields["title"]:
        add(issues, "AVISO", "P07", body_start + 1, f"H1 ({h1!r}) difere do 'title' ({fields['title']!r})")

    if path.stem.lower() != (fields.get("title") or "").lower() and fields:
        add(issues, "AVISO", "P08", 1, f"nome do arquivo ({path.stem!r}) difere do 'title'")

    # Seções obrigatórias e ordem
    found = {}
    for name in REQUIRED_SECTIONS + OPTIONAL_SECTIONS:
        found[name] = find_section(sections, name)

    missing = [name for name in REQUIRED_SECTIONS if not found[name]]
    for name in missing:
        add(issues, "ERRO", "S01", 1, f"seção '## {name}' ausente")

    positions = [found[name][1] for name in REQUIRED_SECTIONS if found[name]]
    if positions != sorted(positions):
        add(issues, "AVISO", "S02", positions[0], "seções obrigatórias fora da ordem recomendada")

    if found["Linhagens"] and found["Habilidades"] and found["Linhagens"][1] > found["Habilidades"][1]:
        add(issues, "ERRO", "S03", found["Linhagens"][1], "'## Linhagens' deve vir antes de '## Habilidades'")

    # Profundidade de heading e seções extras depois de Notas relacionadas
    for i, line in enumerate(body):
        match = re.match(r"^(#{4,})\s+", line)
        if match:
            add(issues, "AVISO", "S04", body_start + i + 1, f"heading nível {len(match.group(1))}; o guia usa no máximo '###'")
    if found["Notas relacionadas"]:
        after = [s for s in sections if s[1] > found["Notas relacionadas"][1]]
        if after:
            add(issues, "AVISO", "S05", after[0][1], f"seção depois de 'Notas relacionadas': {after[0][0]!r}")
        links = re.findall(r"\[\[[^\]]+\]\]", "\n".join(line for _, line in found["Notas relacionadas"][2]))
        if len(links) < 2:
            add(issues, "AVISO", "S06", found["Notas relacionadas"][1], "poucos links em 'Notas relacionadas'")

    # Dificuldade
    if found["Dificuldade"]:
        content = "\n".join(line for _, line in found["Dificuldade"][2])
        if "[!warning]" not in content:
            add(issues, "ERRO", "D01", found["Dificuldade"][1], "a dificuldade deve estar em um callout '[!warning]'")

    # Habilidades
    if found["Habilidades"]:
        content = "\n".join(line for _, line in found["Habilidades"][2])
        tables = parse_tables(found["Habilidades"][2])
        if not tables:
            add(issues, "ERRO", "H01", found["Habilidades"][1], "seção 'Habilidades' sem tabela de habilidades")
        else:
            for line_no, line_text in found["Habilidades"][2]:
                if "|" not in line_text:
                    continue
                if any(re.search(rf"\b{re.escape(attr)}\b", line_text) for attr in ATTRIBUTES) and re.search(r"\+\s*\d", line_text):
                    add(issues, "ERRO", "H02", line_no, "habilidade racial parece conceder bônus de Atributo")
        if "gratuitas" not in content.lower() and "gratuit" not in content.lower():
            add(issues, "AVISO", "H03", found["Habilidades"][1], "a seção não avisa que as habilidades são gratuitas e começam em +0")

    # Talentos
    if not found["Talentos"]:
        return issues

    talent_line, talent_content = found["Talentos"][1], found["Talentos"][2]
    section_text = "\n".join(line for _, line in talent_content)
    normalized = re.sub(r"[*_]", "", section_text).lower()
    if "escolha três" not in normalized and "escolha tres" not in normalized:
        add(issues, "AVISO", "T01", talent_line, "a introdução não diz 'Escolha três' talentos")

    tables = parse_tables(talent_content)
    summary = tables[0] if tables else []
    rows = table_rows(summary)
    if not rows:
        add(issues, "ERRO", "T02", talent_line, "seção 'Talentos' sem tabela-resumo")
        table_names: list[tuple[str, int]] = []
    else:
        header = [c.lower() for c in summary[0][1]]
        if "talento" not in header:
            add(issues, "ERRO", "T03", summary[0][0], "tabela-resumo sem coluna 'Talento'")
            table_names = []
        else:
            idx = header.index("talento")
            table_names = []
            for line_no, cells in rows:
                name = cells[idx] if idx < len(cells) else ""
                if name:
                    table_names.append((name, line_no))
            if "efeito" not in header:
                add(issues, "AVISO", "T04", summary[0][0], "tabela-resumo sem coluna 'Efeito'")
            if not any("habilidade base" in h or "casta" in h or "linhagem" in h for h in header):
                add(issues, "AVISO", "T05", summary[0][0], "tabela-resumo sem coluna de Habilidade Base/Castas")

    if len(table_names) < 3:
        add(issues, "ERRO", "T06", talent_line, f"pool com {len(table_names)} talento(s); o mínimo é 3")

    seen = set()
    for name, line_no in table_names:
        key = name.lower()
        if key in seen:
            add(issues, "ERRO", "T07", line_no, f"talento duplicado na tabela: {name!r}")
        seen.add(key)

    cards = card_blocks(body, body_start)
    cards = [c for c in cards if c[1] >= talent_line]
    card_by_name = {}
    for name, line_no, text_block in cards:
        key = name.lower()
        if key in card_by_name:
            add(issues, "ERRO", "C01", line_no, f"card duplicado: {name!r}")
        card_by_name[key] = (name, line_no, text_block)

    for name, line_no in table_names:
        if name.lower() not in card_by_name:
            add(issues, "ERRO", "C02", line_no, f"talento {name!r} sem card '> [!note]-'")
    table_keys = {name.lower() for name, _ in table_names}
    for key, (name, line_no, _) in card_by_name.items():
        if key not in table_keys:
            add(issues, "ERRO", "C03", line_no, f"card {name!r} não aparece na tabela-resumo")

    for name, line_no, text_block in card_by_name.values():
        missing_fields = [field for field, regex in FIELD_RES.items() if not regex.search(text_block)]
        if missing_fields:
            add(issues, "ERRO", "C04", line_no, f"card {name!r} sem: {', '.join(missing_fields)}")

        stripped = [re.sub(r"^>\s?", "", line) for line in text_block.splitlines()]
        table_groups: list[list[str]] = []
        current: list[str] = []
        for line in stripped:
            if line.strip().startswith("|"):
                current.append(line)
            elif current:
                table_groups.append(current)
                current = []
        if current:
            table_groups.append(current)

        if not table_groups:
            add(issues, "AVISO", "C05", line_no, f"card {name!r} sem tabela de Nível (aceitável para passivo, confirme)")
        else:
            level_table = None
            for group in table_groups:
                header_cells = [clean_cell(c) for c in group[0].strip().strip("|").split("|")]
                if any("nível" in c.lower() or c.lower() == "nv" for c in header_cells):
                    level_table = group
                    break
            if level_table is None:
                add(issues, "AVISO", "C06", line_no, f"card {name!r} tem tabela, mas nenhuma com coluna 'Nível'")
            else:
                body_rows = [line for line in level_table[1:] if not is_separator([clean_cell(c) for c in line.strip().strip("|").split("|")])]
                has_zero = False
                for line in body_rows:
                    first = clean_cell(line.strip().strip("|").split("|")[0])
                    if re.match(r"^0\b|^0\s*[–-]", first):
                        has_zero = True
                        break
                if body_rows and not has_zero:
                    add(issues, "ERRO", "C07", line_no, f"tabela de {name!r} sem linha de Nível 0")

    # Linhas de citação malformadas
    for i, line in enumerate(body):
        if re.match(r"^>>\s*$", line):
            add(issues, "AVISO", "L01", body_start + i + 1, "linha '>>' solta; use '>' para linha em branco dentro do card")

    # Conteúdo proibido na nota pública
    forbidden = [
        (re.compile(r"\[\[[^\]]*meta/[^\]]*\]\]", re.I), "ERRO", "X01", "link para 'meta/' na nota pública"),
        (re.compile(r"\bE\d{2,3}\b"), "ERRO", "X02", "ID de módulo de efeito (E##) na nota pública"),
        (re.compile(r"\bkg\b", re.I), "ERRO", "X03", "peso em quilos; use metas narrativas"),
        (re.compile(r"\bmetros?\b", re.I), "AVISO", "X04", "distância em metros; use a escala canônica"),
        (re.compile(r"\+\s*1\s*PA\s+por\s+turno", re.I), "ERRO", "X05", "cobrança de PA por turno numa ação segurada"),
        (re.compile(r"turnos?\s+máximos?", re.I), "ERRO", "X06", "teto de turnos por Nível"),
        (re.compile(r"pontos?\s+de\s+progressão", re.I), "AVISO", "X07", "termo antigo; use 'Slots de Talento'"),
        (re.compile(r"\bCarisma\b"), "AVISO", "X08", "termo antigo; use 'ações sociais'"),
        (re.compile(r"\bTeto\b"), "AVISO", "X09", "coluna 'Teto' é vaga; nomeie o que ela mede"),
        (re.compile(r"\bstun\b", re.I), "AVISO", "X10", "'stun' não é vocabulário da ficha; descreva a consequência"),
        (re.compile(r"<!--|\bMODELO\b"), "ERRO", "X11", "artefato do modelo não removido"),
        (re.compile(r"\[(?:Nome|Habilidade|Linhagem)\b"), "ERRO", "X12", "placeholder do modelo não preenchido"),
        (re.compile(r"como o efeito", re.I), "AVISO", "X13", "mecânica terceirizada ('como o efeito X')"),
    ]
    for number, line in enumerate(lines, start=1):
        for regex, level, code, message in forbidden:
            if regex.search(line):
                add(issues, level, code, number, message)

    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Valida notas de raça do DDW 2ª Edição.")
    parser.add_argument("files", nargs="+", help="caminho(s) da(s) nota(s) .md")
    parser.add_argument("--no-color", action="store_true", help="desliga as cores")
    args = parser.parse_args()

    use_color = sys.stdout.isatty() and not args.no_color
    red = "\033[31m" if use_color else ""
    yellow = "\033[33m" if use_color else ""
    green = "\033[32m" if use_color else ""
    reset = "\033[0m" if use_color else ""

    total_errors = 0
    total_warnings = 0

    for raw in args.files:
        path = Path(raw)
        if not path.exists():
            print(f"{red}ERRO P00{reset} {raw}: arquivo não encontrado")
            total_errors += 1
            continue

        issues = validate(path)
        errors = [i for i in issues if i.level == "ERRO"]
        warnings = [i for i in issues if i.level == "AVISO"]
        total_errors += len(errors)
        total_warnings += len(warnings)

        print(f"\n{path}")
        for issue in sorted(issues, key=lambda i: (i.line, i.code)):
            color = red if issue.level == "ERRO" else yellow
            print(f"  {color}{issue.level:<5}{reset} {issue.code}  L{issue.line:<4} {issue.message}")
        if not issues:
            print(f"  {green}OK{reset}    estrutura, cards e linguagem sem apontamentos")
        else:
            print(f"  {len(errors)} erro(s), {len(warnings)} aviso(s)")

    print()
    if total_errors:
        print(f"{red}Falhou:{reset} {total_errors} erro(s), {total_warnings} aviso(s).")
        return 1
    print(f"{green}OK:{reset} 0 erros, {total_warnings} aviso(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
