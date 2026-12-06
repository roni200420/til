"""Gera o índice do README a partir das notas (um .md por nota, uma pasta por assunto).

Uso:
    python gerar_indice.py            # reescreve o README.md
    python gerar_indice.py --check    # falha se o README estiver desatualizado (usado no CI)
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

RAIZ = Path(__file__).parent
README = RAIZ / "README.md"
INICIO = "<!-- indice:inicio -->"
FIM = "<!-- indice:fim -->"


def titulo(arquivo: Path) -> str:
    for linha in arquivo.read_text(encoding="utf-8").splitlines():
        if linha.startswith("# "):
            return linha[2:].strip()
    return arquivo.stem.replace("-", " ")


def montar_indice() -> str:
    pastas = sorted(p for p in RAIZ.iterdir() if p.is_dir() and not p.name.startswith("."))
    blocos: list[str] = []
    total = 0
    for pasta in pastas:
        notas = sorted(pasta.glob("*.md"))
        if not notas:
            continue
        total += len(notas)
        blocos.append(f"### {pasta.name}\n")
        blocos.extend(f"- [{titulo(n)}]({pasta.name}/{n.name})" for n in notas)
        blocos.append("")
    cabecalho = f"{total} notas até agora.\n"
    return "\n".join([INICIO, cabecalho, *blocos, FIM])


def readme_atualizado() -> str:
    atual = README.read_text(encoding="utf-8")
    antes, _, resto = atual.partition(INICIO)
    _, _, depois = resto.partition(FIM)
    return antes + montar_indice() + depois


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="só verifica, não escreve")
    args = parser.parse_args()

    novo = readme_atualizado()
    if args.check:
        if novo != README.read_text(encoding="utf-8"):
            print("README.md desatualizado: rode `python gerar_indice.py`.")
            return 1
        print("README.md em dia.")
        return 0
    README.write_text(novo, encoding="utf-8", newline="\n")
    print("README.md atualizado.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
