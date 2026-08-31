"""linkcheck: encuentra enlaces relativos rotos en un arbol de archivos
Markdown.

Uso: uv run python linkcheck.py [directorio]   (por defecto: directorio actual)
Codigo de salida: 0 si no hay enlaces rotos, 1 si encuentra alguno (util
para un hook de pre-commit o un paso de CI).

Alcance deliberado de prototipo (ver README.md de este experimento):
- Solo enlaces relativos de la forma [texto](ruta) y ![alt](ruta) -- no
  valida URLs externas (http/https), ni anclas (#seccion) dentro del
  archivo destino, solo que el archivo/recurso exista.
- Ignora bloques de codigo (``` ... ```) para no marcar como enlaces
  ejemplos de sintaxis markdown dentro de documentacion sobre markdown.
"""

import re
import sys
from dataclasses import dataclass
from pathlib import Path

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
FENCE_RE = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")


@dataclass
class BrokenLink:
    source_file: Path
    target: str
    resolved: Path


def strip_code(text: str) -> str:
    text = FENCE_RE.sub("", text)
    return INLINE_CODE_RE.sub("", text)


def is_external(target: str) -> bool:
    return target.startswith(
        ("http://", "https://", "mailto:", "tel:", "#")
    )


def resolve_target(source_file: Path, root: Path, target: str) -> Path:
    target_path = target.split("#", 1)[0]
    if not target_path:
        return None
    if target_path.startswith("/"):
        return (root / target_path.lstrip("/")).resolve()
    return (source_file.parent / target_path).resolve()


def check_tree(root: Path) -> list[BrokenLink]:
    broken = []
    for md_file in sorted(root.rglob("*.md")):
        text = strip_code(md_file.read_text(encoding="utf-8", errors="ignore"))
        for match in LINK_RE.finditer(text):
            target = match.group(1)
            if is_external(target):
                continue
            resolved = resolve_target(md_file, root, target)
            if resolved is None:
                continue
            if not resolved.exists():
                broken.append(BrokenLink(md_file, target, resolved))
    return broken


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path.cwd()
    if not root.is_dir():
        print(f"error: '{root}' no es un directorio", file=sys.stderr)
        return 2

    broken = check_tree(root)

    if not broken:
        total_files = len(list(root.rglob("*.md")))
        print(f"OK — sin enlaces rotos ({total_files} archivos .md revisados en {root})")
        return 0

    by_file: dict[Path, list[BrokenLink]] = {}
    for item in broken:
        by_file.setdefault(item.source_file, []).append(item)

    for source_file, items in by_file.items():
        print(f"{source_file.relative_to(root)}")
        for item in items:
            print(f"  ✗ [{item.target}] -> no existe: {item.resolved}")

    print(f"\n{len(broken)} enlace(s) roto(s) en {len(by_file)} archivo(s).")
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
