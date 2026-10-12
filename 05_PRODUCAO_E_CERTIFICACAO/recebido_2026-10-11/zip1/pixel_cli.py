#!/usr/bin/env python3
"""PIXEL — CLI de evidências reproduzíveis para o protótipo RIC.

Este programa não é um sistema criptográfico nem uma certificação de segurança.
Ele executa invariantes matemáticas documentadas e gera evidências locais.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import pathlib
import sys
from collections import deque
from dataclasses import asdict, dataclass
from typing import Iterable

VERSION = "0.1.0"


def edges_for(n: int) -> list[tuple[int, int]]:
    return list(itertools.combinations(range(n), 2))


def graph_from_mask(n: int, mask: int) -> set[tuple[int, int]]:
    es = edges_for(n)
    return {e for i, e in enumerate(es) if mask & (1 << i)}


def components(n: int, edges: set[tuple[int, int]]) -> int:
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b); adj[b].append(a)
    seen: set[int] = set(); count = 0
    for root in range(n):
        if root in seen:
            continue
        count += 1; q = [root]; seen.add(root)
        while q:
            v = q.pop()
            for w in adj[v]:
                if w not in seen:
                    seen.add(w); q.append(w)
    return count


def beta1(n: int, edges: set[tuple[int, int]]) -> int:
    return len(edges) - n + components(n, edges)


def permute_graph(n: int, edges: set[tuple[int, int]], permutation: tuple[int, ...]) -> set[tuple[int, int]]:
    return {tuple(sorted((permutation[a], permutation[b]))) for a, b in edges}


def signature(n: int, edges: set[tuple[int, int]]) -> tuple[int, int, int, tuple[int, ...]]:
    degrees = tuple(sorted(sum(v in e for e in edges) for v in range(n)))
    return (n, len(edges), components(n, edges), degrees)


def prove_ric(n: int = 4) -> dict:
    if n < 1 or n > 6:
        raise ValueError("n deve estar entre 1 e 6")
    edge_count = len(edges_for(n)); total = 1 << edge_count
    permutations = list(itertools.permutations(range(n)))
    euler_ok = True; permutation_ok = True; checked = 0
    for mask in range(total):
        graph = graph_from_mask(n, mask)
        b0 = components(n, graph)
        b1 = beta1(n, graph)
        euler_ok &= (b1 == len(graph) - n + b0)
        base = signature(n, graph)
        permutation_ok &= all(signature(n, permute_graph(n, graph, p)) == base for p in permutations)
        checked += 1
    return {
        "version": VERSION, "n_vertices": n, "graphs_checked": checked,
        "permutations_checked_per_graph": len(permutations),
        "claims": {
            "euler_beta1": {"status": "PASS" if euler_ok else "FAIL", "formula": "β₁ = |E| − |V| + β₀"},
            "signature_invariant_under_relabeling": {"status": "PASS" if permutation_ok else "FAIL"},
        },
        "limitations": [
            "A prova cobre apenas os grafos finitos enumerados neste experimento.",
            "Não prova segurança criptográfica, indistinguibilidade ou robustez de imagem.",
            "Não substitui auditoria independente nem testes do canal de imagens.",
        ],
    }


def canonical_json(value: object) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def make_manifest(root: pathlib.Path) -> dict:
    files = []
    for path in sorted(root.rglob("*")):
        if (path.is_file() and ".git" not in path.parts and "__pycache__" not in path.parts
                and path.suffix != ".pyc" and path.name != "MANIFEST.json"):
            files.append({"path": path.relative_to(root).as_posix(), "sha256": sha256_file(path), "bytes": path.stat().st_size})
    payload = {"format": "PIXEL-MANIFEST-1", "version": VERSION, "files": files}
    payload["manifest_sha256"] = hashlib.sha256(canonical_json(payload)).hexdigest()
    return payload


def cmd_prove(args: argparse.Namespace) -> int:
    report = prove_ric(args.vertices)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if all(c["status"] == "PASS" for c in report["claims"].values()) else 1


def cmd_manifest(args: argparse.Namespace) -> int:
    manifest = make_manifest(pathlib.Path(args.root).resolve())
    output = pathlib.Path(args.output)
    output.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"manifesto escrito: {output} ({len(manifest['files'])} arquivos)")
    print(f"manifest_sha256: {manifest['manifest_sha256']}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="pixel", description="PIXEL: provas reproduzíveis do protótipo RIC")
    sub = p.add_subparsers(dest="command", required=True)
    prove = sub.add_parser("prove", help="executa invariantes enumerativas")
    prove.add_argument("--vertices", type=int, default=4)
    prove.set_defaults(func=cmd_prove)
    man = sub.add_parser("manifest", help="gera manifesto SHA-256 dos artefatos")
    man.add_argument("--root", default=".")
    man.add_argument("--output", default="MANIFEST.json")
    man.set_defaults(func=cmd_manifest)
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        raise SystemExit(130)
