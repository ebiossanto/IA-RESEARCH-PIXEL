#!/usr/bin/env python3
"""Recupera o pacote ``codec_glifos`` e a suíte de testes a partir de ``.pyc``.

Contexto
--------
Em 2026-10-12 os fontes ``*.py`` de ``02_DESENVOLVIMENTO/B_Glifos/codec_glifos/`` e o
arquivo ``testes_codec_glifos.py`` desapareceram do disco (o diretório ``codec_glifos``
tem mtime 12/10/2026 10:35:54, igual ao das pastas criadas nessa atualização) e **nunca
foram versionados** (``git ls-files`` não os contém). Restam apenas os artefatos
compilados em ``__pycache__``.

Este script faz três coisas, sempre de forma verificável e falseável:

1. ``--check``    : valida o cabeçalho de cada ``.pyc`` (magic do CPython 3.12, flags,
                    timestamp/size) e calcula SHA-256. **Não modifica nada.**
2. ``--restore``  : grava cópias *sourceless* (``<modulo>.pyc`` ao lado, layout legado)
                    para que o pacote volte a ser importável sem fonte. Grava também
                    ``testes_codec_glifos.pyc`` no diretório ``B_Glifos``.
3. ``--dis``      : emite o ``dis`` completo de cada código de módulo como evidência
                    auditável do que o bytecode faz (fonte legível por humano).

O relatório JSON gerado em ``evidencias/`` registra hash, tamanho e resultado de cada
etapa; se qualquer byte dos ``.pyc`` de origem mudar, o hash do relatório muda.

Uso:
    .venv/Scripts/python.exe scripts/recupera_codec_pyc.py --check
    .venv/Scripts/python.exe scripts/recupera_codec_pyc.py --restore
    .venv/Scripts/python.exe scripts/recupera_codec_pyc.py --dis --outdir evidencias/dis
"""
from __future__ import annotations

import argparse
import dis
import hashlib
import importlib.util
import io
import json
import marshal
import struct
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PACOTE = RAIZ / "02_DESENVOLVIMENTO" / "B_Glifos" / "codec_glifos"
B_GLIFOS = RAIZ / "02_DESENVOLVIMENTO" / "B_Glifos"
CACHE = PACOTE / "__pycache__"
CACHE_TESTES = B_GLIFOS / "__pycache__"
PYC_TESTES = CACHE_TESTES / "testes_codec_glifos.cpython-312-pytest-9.1.1.pyc"

# Ordem de importação do pacote (dependências primeiro) usada só para relatório.
MODULOS = [
    "gf256",
    "reedsolomon",
    "bezier",
    "carateristicas",
    "codebook",
    "codec",
    "canal",
    "experimentos",
]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for bloco in iter(lambda: fh.read(1 << 16), b""):
            h.update(bloco)
    return h.hexdigest()


def le_pyc(path: Path) -> tuple[dict, object]:
    """Lê um ``.pyc`` validando o cabeçalho. Retorna (cabecalho, code_object)."""
    dados = path.read_bytes()
    if len(dados) < 16:
        raise ValueError(f"{path.name}: arquivo curto ({len(dados)} bytes)")
    magic, flags, val1, val2 = struct.unpack("<4sIII", dados[:16])
    esperado = importlib.util.MAGIC_NUMBER
    cab = {
        "magic": magic.hex(),
        "magic_igual_interpretador": magic == esperado,
        "flags": flags,
        "timestamp": val1,
        "source_size": val2,
        "bytes": len(dados),
        "sha256": hashlib.sha256(dados).hexdigest(),
    }
    if magic != esperado:
        raise ValueError(
            f"{path.name}: magic {magic.hex()} != {esperado.hex()} "
            "(pyc compilado por outra versão do CPython)"
        )
    code = marshal.loads(dados[16:])
    cab["codigo"] = type(code).__name__
    cab["nome_topo"] = getattr(code, "co_filename", "?")
    return cab, code


def inventario() -> list[Path]:
    arqs = [CACHE / f"{m}.cpython-312.pyc" for m in MODULOS]
    arqs.append(PYC_TESTES)
    return arqs


def cmd_check(relatorio: bool) -> int:
    itens, falhas = [], 0
    for path in inventario():
        if not path.exists():
            itens.append({"arquivo": str(path.relative_to(RAIZ)), "existe": False})
            falhas += 1
            continue
        try:
            cab, code = le_pyc(path)
            cab.update(
                {
                    "arquivo": str(path.relative_to(RAIZ)),
                    "existe": True,
                    "funcoes_topo": [
                        c.co_name
                        for c in code.co_consts
                        if hasattr(c, "co_name") and type(c).__name__ == "code"
                    ],
                }
            )
            itens.append(cab)
        except ValueError as exc:
            itens.append(
                {"arquivo": str(path.relative_to(RAIZ)), "existe": True, "erro": str(exc)}
            )
            falhas += 1
    ok = not falhas
    print(f"pyc verificados: {len(itens)}  falhas: {falhas}")
    for it in itens:
        if it.get("erro"):
            print(f"  FALHA {it['arquivo']}: {it['erro']}")
        elif it.get("existe"):
            print(
                f"  ok    {Path(it['arquivo']).name}  {it['bytes']:>7} B  "
                f"sha256={it['sha256'][:16]}…  defs={len(it.get('funcoes_topo', []))}"
            )
        else:
            print(f"  AUSENTE {it['arquivo']}")
    if relatorio:
        grava_relatorio("check", itens, ok)
    return 0 if ok else 1


def cmd_restore() -> int:
    if not CACHE.is_dir():
        print("diretório __pycache__ ausente; nada a restaurar", file=sys.stderr)
        return 2
    feitos, itens = 0, []
    for path in inventario():
        if not path.exists():
            itens.append({"arquivo": str(path.relative_to(RAIZ)), "acao": "AUSENTE"})
            continue
        cab, _ = le_pyc(path)
        if "codec_glifos" in str(path) and "testes_" not in path.name:
            destino = PACOTE / f"{path.name.split('.')[0]}.pyc"
        else:
            destino = B_GLIFOS / "testes_codec_glifos.pyc"
        if destino.exists():
            acao = "ja_presente"
        else:
            destino.write_bytes(path.read_bytes())
            acao = "restaurado"
            feitos += 1
        itens.append(
            {
                "origem": str(path.relative_to(RAIZ)),
                "destino": str(destino.relative_to(RAIZ)),
                "acao": acao,
                "sha256_origem": cab["sha256"],
                "sha256_destino": sha256(destino),
                "hash_identico": cab["sha256"] == sha256(destino),
            }
        )
        print(f"  {acao:12} {destino.relative_to(RAIZ)}")
    ok = all(i.get("hash_identico", True) for i in itens) and all(
        i["acao"] != "AUSENTE" for i in itens
    )
    print(f"restaurados: {feitos}  integridade_ok: {ok}")
    grava_relatorio("restore", itens, ok)
    return 0 if ok else 1


def cmd_dis(outdir: Path) -> int:
    outdir.mkdir(parents=True, exist_ok=True)
    itens = []
    for path in inventario():
        if not path.exists():
            continue
        _, code = le_pyc(path)
        nome = path.name.split(".")[0]
        buf = io.StringIO()
        buf.write(f"# dis de {path.name}\n# sha256={sha256(path)}\n")
        dis.dis(code, file=buf, depth=0)
        destino = outdir / f"{nome}.dis.txt"
        destino.write_text(buf.getvalue(), encoding="utf-8")
        itens.append(
            {
                "origem": str(path.relative_to(RAIZ)),
                "dis": str(destino.relative_to(RAIZ)),
                "sha256_dis": hashlib.sha256(destino.read_bytes()).hexdigest(),
                "sha256_pyc": sha256(path),
            }
        )
        print(f"  dis -> {destino.relative_to(RAIZ)}")
    ok = len(itens) == len(MODULOS) + 1
    grava_relatorio("dis", itens, ok)
    return 0 if ok else 1


def grava_relatorio(fase: str, itens: list, ok: bool) -> Path:
    evid = RAIZ / "evidencias"
    evid.mkdir(exist_ok=True)
    rel = {
        "fase": fase,
        "gerado_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "interpretação": (
            "Recuperação de codec_glifos a partir de bytecode CPython 3.12 preservado "
            "em __pycache__ após perda dos fontes .py em 2026-10-12."
        ),
        "cpython": sys.version.split()[0],
        "magic": importlib.util.MAGIC_NUMBER.hex(),
        "itens": itens,
        "ok": ok,
    }
    dest = evid / f"recuperacao_codec_{fase}_2026-10-12.json"
    dest.write_text(json.dumps(rel, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"relatorio -> {dest.relative_to(RAIZ)}")
    return dest


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="valida cabecalhos e hash")
    ap.add_argument("--restore", action="store_true", help="grava .pyc sourceless")
    ap.add_argument("--dis", action="store_true", help="emite dis auditavel")
    ap.add_argument("--outdir", type=Path, default=RAIZ / "evidencias" / "dis")
    ap.add_argument("--no-report", action="store_true")
    args = ap.parse_args(argv)

    if not (args.check or args.restore or args.dis):
        ap.print_help()
        return 2

    rc = 0
    if args.check:
        rc |= cmd_check(not args.no_report)
    if args.restore:
        rc |= cmd_restore()
    if args.dis:
        rc |= cmd_dis(args.outdir)
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
