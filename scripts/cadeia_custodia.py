#!/usr/bin/env python3
"""Cadeia de custódia e assinatura digital das evidências do projeto PIXEL.

O que este script faz (e o que **não** faz)
--------------------------------------------
Faz:
  * ``chave``         — gera (uma única vez) um par Ed25519. A chave privada fica **fora**
                        do repositório (``%USERPROFILE%\\.pixel\\chaves``); só a pública é
                        versionada em ``evidencias/chaves/``.
  * ``manifesto``     — calcula SHA-256 de cada arquivo sob as raízes indicadas e monta um
                        manifesto encadeado: cada manifesto carrega o hash do anterior
                        (``prev_hash``), formando uma cadeia impossível de editar por
                        trás sem romper a verificação.
  * ``assinar``       — assina o manifesto com Ed25519 (o campo ``assinatura`` é anexado
                        *depois* do hash canônico do restante).
  * ``verificar``     — reverifica: (a) hash de cada arquivo ainda bate, (b) a assinatura
                        Ed25519 é válida para a pública versionada, (c) o encadeamento
                        ``prev_hash`` fecha com o manifesto anterior.
                        Com ``--tudo`` percorre a cadeia inteira: assinatura e elo são
                        exigidos em **todos**; o batimento com a árvore de trabalho só é
                        exigido no **último** manifesto (os anteriores são snapshots
                        assinados — arquivos que mudaram depois são reportados como
                        *deriva informativa*, não como falha).

Não faz (e o documento de revisão criptográfica diz isso explicitamente):
não é carimbo de tempo de terceiro, não há PKI/PGP confiável, quem tem a chave privada
pode forjar a cadeia inteira, e o armazenamento não é imutável (WORM).

Falseabilidade
--------------
``python scripts/cadeia_custodia.py verificar --manifesto <corrente>`` **deve** falhar
(código de saída != 0) se qualquer byte assinado for alterado, se um arquivo mudar, se um
elo da cadeia for removido ou se a assinatura for removida/alterada. ``verificar --tudo``
também deve falhar se a assinatura, o elo ou o snapshot **corrente** estiverem errados.
Há teste automatizado em ``tests/test_cadeia_custodia.py`` (7 tentativas de falsificação).

Uso
---
    python scripts/cadeia_custodia.py chave
    python scripts/cadeia_custodia.py manifesto --raiz . --rotulo "estado 2026-10-12"
    python scripts/cadeia_custodia.py assinar  --manifesto evidencias/cadeia/manifesto_0002.json
    python scripts/cadeia_custodia.py verificar --manifesto evidencias/cadeia/manifesto_0002.json
    python scripts/cadeia_custodia.py verificar --tudo
"""
from __future__ import annotations

import argparse
import base64
import datetime as dt
import hashlib
import json
import os
import platform
import sys
from pathlib import Path

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)

RAIZ = Path(__file__).resolve().parent.parent
EVID = RAIZ / "evidencias"
CADEIA = EVID / "cadeia"
PUB_DIR = EVID / "chaves"
DIR_FORA_REPO = Path(os.environ.get("PIXEL_CHAVE_DIR", str(Path.home() / ".pixel" / "chaves")))
PRIV_FORA = DIR_FORA_REPO / "chave_ed25519_pixel.pem"
PUB_REPO = PUB_DIR / "chave_ed25519_pixel.pem"
FPR_REPO = PUB_DIR / "chave_ed25519_pixel.fpr.txt"

# Arquivos que nunca entram no manifesto (variáveis de execução, caches e a própria
# cadeia). Exclusão de diretório vale em QUALQUER nível do caminho — não só na raiz:
# em 12/10 um `.pytest_cache/` aninhado (02_DESENVOLVIMENTO/B_Glifos/) foi hasheado
# por acidente e a limpeza de caches depois fez `verificar --tudo` acusar "ausente".
EXCLUIR_PREFIXOS = (
    "evidencias/cadeia/",
    "evidencias/chaves/",
)
EXCLUIR_DIRS = {".git", ".venv", "__pycache__", ".pytest_cache"}
EXCLUIR_SUFIXOS = (".pyc", ".pyo", ".pem")


def _excluido(rel: str) -> bool:
    rel = rel.replace("\\", "/")
    partes = rel.split("/")
    if any(p in EXCLUIR_DIRS for p in partes[:-1]):
        return True
    return rel.startswith(EXCLUIR_PREFIXOS) or rel.endswith(EXCLUIR_SUFIXOS)


def sha256_arquivo(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for bloco in iter(lambda: fh.read(1 << 16), b""):
            h.update(bloco)
    return h.hexdigest()


def canonico(obj) -> bytes:
    """Serialização canônica e determinística (ordem de chaves estável)."""
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode(
        "utf-8"
    )


def carrega_chaves() -> tuple[Ed25519PrivateKey, bytes, str]:
    if not PRIV_FORA.exists():
        raise SystemExit(
            f"chave privada ausente: {PRIV_FORA}\n"
            "Gere com: python scripts/cadeia_custodia.py chave"
        )
    priv = serialization.load_pem_private_key(PRIV_FORA.read_bytes(), password=None)
    pub = priv.public_key().public_bytes(
        serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo
    )
    fpr = hashlib.sha256(pub).hexdigest()
    return priv, pub, fpr


def cmd_chave(_) -> int:
    DIR_FORA_REPO.mkdir(parents=True, exist_ok=True)
    PUB_DIR.mkdir(parents=True, exist_ok=True)
    if PRIV_FORA.exists():
        print(f"chave privada ja existe (nao sera substituida): {PRIV_FORA}")
    else:
        priv = Ed25519PrivateKey.generate()
        PRIV_FORA.write_bytes(
            priv.private_bytes(
                serialization.Encoding.PEM,
                serialization.PrivateFormat.PKCS8,
                serialization.NoEncryption(),
            )
        )
        try:
            os.chmod(PRIV_FORA, 0o600)
        except OSError:  # pragma: no cover - Windows sem POSIX perms
            pass
        print(f"chave privada gerada (FORA do repositorio): {PRIV_FORA}")
    _, pub, fpr = carrega_chaves()
    PUB_REPO.write_bytes(pub)
    FPR_REPO.write_text(fpr + "\n", encoding="utf-8")
    print(f"chave publica versionada: {PUB_REPO.relative_to(RAIZ)}")
    print(f"fingerprints sha256(chave publica PEM): {fpr}")
    return 0


def coleta_arquivos(raizes: list[str]) -> list[dict]:
    vistos: dict[str, dict] = {}
    for raiz in raizes:
        base = (RAIZ / raiz).resolve()
        if base.is_file():
            rel = str(base.relative_to(RAIZ)).replace("\\", "/")
            if not _excluido(rel):
                vistos[rel] = {
                    "path": rel,
                    "bytes": base.stat().st_size,
                    "sha256": sha256_arquivo(base),
                }
            continue
        for path in sorted(base.rglob("*")):
            if not path.is_file():
                continue
            rel = str(path.relative_to(RAIZ)).replace("\\", "/")
            if _excluido(rel):
                continue
            vistos[rel] = {
                "path": rel,
                "bytes": path.stat().st_size,
                "sha256": sha256_arquivo(path),
            }
    return [vistos[k] for k in sorted(vistos)]


def proximo_numero() -> int:
    CADEIA.mkdir(parents=True, exist_ok=True)
    existentes = sorted(CADEIA.glob("manifesto_*.json"))
    if not existentes:
        return 1
    ultimo = existentes[-1].stem.split("_")[1]
    return int(ultimo) + 1


def hash_manifesto(caminho: Path) -> str:
    dados = json.loads(caminho.read_text(encoding="utf-8"))
    dados.pop("assinatura", None)
    return hashlib.sha256(canonico(dados)).hexdigest()


def cmd_manifesto(args) -> int:
    CADEIA.mkdir(parents=True, exist_ok=True)
    numero = proximo_numero()
    anterior = CADEIA / f"manifesto_{numero - 1:04d}.json"
    arquivos = coleta_arquivos(args.raiz)
    corpo = {
        "seq": numero,
        "prev_hash": hash_manifesto(anterior) if anterior.exists() else "GENESIS",
        "gerado_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "rotulo": args.rotulo,
        "ambiente": {
            "python": sys.version.split()[0],
            "plataforma": platform.platform(),
            "hostname": platform.node(),
        },
        "raizes": args.raiz,
        "n_arquivos": len(arquivos),
        "arquivos": arquivos,
        "resumo": hashlib.sha256(canonico(arquivos)).hexdigest(),
    }
    destino = CADEIA / f"manifesto_{numero:04d}.json"
    destino.write_text(
        json.dumps(corpo, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(f"manifesto {numero:04d}: {len(arquivos)} arquivos -> {destino.relative_to(RAIZ)}")
    print(f"prev_hash: {corpo['prev_hash']}")
    print(f"resumo dos arquivos: {corpo['resumo']}")
    print("proximo passo: python scripts/cadeia_custodia.py assinar --manifesto "
          f"{destino.relative_to(RAIZ)}")
    return 0


def cmd_assinar(args) -> int:
    caminho = Path(args.manifesto)
    if not caminho.is_absolute():
        caminho = RAIZ / caminho
    priv, _, fpr = carrega_chaves()
    dados = json.loads(caminho.read_text(encoding="utf-8"))
    if "assinatura" in dados:
        print("manifesto ja assinado; refaça o manifesto para alterar", file=sys.stderr)
        return 1
    corpo = canonico(dados)
    assinatura = priv.sign(corpo)
    dados["assinatura"] = {
        "algoritmo": "Ed25519",
        "chave_publica_sha256": fpr,
        "assinatura_b64": base64.b64encode(assinatura).decode("ascii"),
        "assinado_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    caminho.write_text(
        json.dumps(dados, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(f"assinado (Ed25519): {caminho.relative_to(RAIZ) if caminho.is_relative_to(RAIZ) else caminho}")
    return 0


def verifica_um(
    caminho: Path, verificado_por_anterior: str | None, *, checar_cadeia: bool = True,
    deriva_e_info: bool = False,
) -> dict:
    dados = json.loads(caminho.read_text(encoding="utf-8"))
    res: dict = {"manifesto": caminho.name, "seq": dados.get("seq"), "problemas": []}

    assinatura = dados.pop("assinatura", None)
    if not assinatura:
        res["problemas"].append("sem campo assinatura")
    else:
        pub = None
        if not PUB_REPO.exists():
            res["problemas"].append("chave publica versionada ausente")
        else:
            pub = serialization.load_pem_public_key(PUB_REPO.read_bytes())
            if not isinstance(pub, Ed25519PublicKey):
                res["problemas"].append("chave publica versionada nao e Ed25519")
                pub = None
        if pub is not None:
            try:
                pub.verify(
                    base64.b64decode(assinatura["assinatura_b64"]),
                    canonico(dados),
                )
                res["assinatura"] = "VALIDA"
            except (InvalidSignature, ValueError):
                res["problemas"].append("assinatura Ed25519 INVALIDA")

    if checar_cadeia and verificado_por_anterior is not None and (
        dados.get("prev_hash") != verificado_por_anterior
    ):
        res["problemas"].append(
            f"elo de cadeia quebrado: prev_hash={dados.get('prev_hash')} != {verificado_por_anterior}"
        )
    if checar_cadeia and verificado_por_anterior is None and dados.get("prev_hash") not in (
        "GENESIS",
        None,
    ):
        res["problemas"].append("primeiro manifesto nao comeca em GENESIS")

    # Arquivos: num manifesto ANTIGO, o arquivo pode ter mudado legítimamente depois do
    # registro (deriva da árvore de trabalho) — isso NÃO é adulteração do registro, que é
    # protegida pela assinatura. Só exige bate-com-a-árvore o manifesto corrente
    # (deriva_e_info=False), que é o snapshot que se espera igual ao HEAD.
    falhas: list[str] = []
    deriva: list[str] = []
    destino = deriva if deriva_e_info else falhas
    for item in dados.get("arquivos", []):
        path = RAIZ / item["path"]
        if not path.exists():
            destino.append(f"ausente: {item['path']}")
            continue
        tamanho_ok = path.stat().st_size == item["bytes"]
        if not tamanho_ok:
            destino.append(f"tamanho difere: {item['path']}")
        if sha256_arquivo(path) != item["sha256"]:
            destino.append(f"sha256 difere: {item['path']}")
    res["arquivos_verificados"] = len(dados.get("arquivos", []))
    res["arquivos_com_falha"] = falhas
    res["arquivos_com_deriva"] = deriva
    res["deriva_e_info"] = deriva_e_info
    res["ok"] = not res["problemas"] and not falhas
    res["hash_do_manifesto"] = hashlib.sha256(canonico(dados)).hexdigest()
    return res


def cmd_verificar(args) -> int:
    if args.tudo:
        alvos = sorted(CADEIA.glob("manifesto_*.json"))
        esperado_anterior = None
        rc = 0
        ultimo = alvos[-1] if alvos else None
        for alvo in alvos:
            # só o manifesto corrente tem que bater com a árvore de trabalho atual;
            # os anteriores são snapshots assinados (deriva de arquivo vira informativo)
            res = verifica_um(alvo, esperado_anterior, deriva_e_info=(alvo != ultimo))
            esperado_anterior = res["hash_do_manifesto"]
            imprime(res)
            rc |= 0 if res["ok"] else 1
        if not alvos:
            print("nenhum manifesto em evidencias/cadeia/", file=sys.stderr)
            return 1
        return rc
    if not args.manifesto:
        print("informe --manifesto <caminho> (ou use --tudo)", file=sys.stderr)
        return 2
    caminho = Path(args.manifesto)
    if not caminho.is_absolute():
        caminho = RAIZ / caminho
    res = verifica_um(caminho, None, checar_cadeia=False)
    imprime(res)
    return 0 if res["ok"] else 1


def imprime(res: dict) -> None:
    status = "OK" if res["ok"] else "FALHOU"
    extra = " (deriva de arquivos = informativo)" if res.get("deriva_e_info") else ""
    print(f"[{status}] {res['manifesto']} (seq {res['seq']}) "
          f"arquivos={res.get('arquivos_verificados')} assinatura={res.get('assinatura', 'ausente')}{extra}")
    for p in res["problemas"]:
        print(f"   - {p}")
    for f in res.get("arquivos_com_falha", []):
        print(f"   - {f}")
    if res.get("arquivos_com_deriva"):
        n = len(res["arquivos_com_deriva"])
        exemplos = "; ".join(res["arquivos_com_deriva"][:3])
        print(f"   · {n} arquivo(s) mudou depois deste snapshot (informativo): {exemplos}"
              + (" …" if n > 3 else ""))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("chave", help="gera par Ed25519 (privada fora do repo)")
    m = sub.add_parser("manifesto", help="gera manifesto SHA-256 encadeado")
    m.add_argument("--raiz", action="append", required=True,
                   help="raiz relativa ao repo (repita para varias)")
    m.add_argument("--rotulo", default="sem rotulo")
    a = sub.add_parser("assinar", help="assina o manifesto com Ed25519")
    a.add_argument("--manifesto", required=True)
    v = sub.add_parser("verificar", help="verifica arquivos + assinatura + cadeia")
    v.add_argument("--manifesto")
    v.add_argument("--tudo", action="store_true", help="verifica a cadeia inteira")
    args = ap.parse_args(argv)

    if args.cmd == "chave":
        return cmd_chave(args)
    if args.cmd == "manifesto":
        if not args.raiz:
            ap.error("--raiz obrigatorio")
        return cmd_manifesto(args)
    if args.cmd == "assinar":
        return cmd_assinar(args)
    if args.cmd == "verificar":
        if not args.manifesto and not args.tudo:
            ap.error("informe --manifesto ou --tudo")
        return cmd_verificar(args)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
