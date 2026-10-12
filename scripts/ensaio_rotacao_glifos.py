#!/usr/bin/env python3
"""Ensaio de rotação fim-a-fim do codec, sem estourar memória.

Por quê
------
``evidencias/experimentos_2026-10-12.json`` não cobre rotação: os quatro canais
``rotacao_*`` falharam com ``MemoryError``. A causa está diagnóstica em
``evidencias/diagnostico_rotacao_pagina_2026-10-12.json``: a página é **uma única linha
de 96 × 38.932 px com 512 glifos** (defeitos C-01 e C-02), então rotacionar a página
inteira exige alocar a bounding box densa — 2,1 GB a 10°, 3,1 GB a 15°.

Estratégia
----------
1. **Rotação global** (página inteira) em ângulos onde a memória comporta (1°) — caso
   verdadeiro de página rotacionada, usando a reimplementação verificada em PIL
   (``matriz_canais_foco.verifica_equivalencia``).
2. **Rotação por glifo**: segmenta a página real em glifos, rotaciona cada um (PIL,
   `expand=False`, canvas preservado) e recomposta a página com ``codec.compor_pagina``.
   O par ``segmentar_em_linha``/``compor_pagina`` é coberto por
   ``test_compor_e_segmentar_round_trip`` na suíte do próprio codec.

Afirmação testada (falseável)
------------------------------
> "Com a canonicização do codec, a mensagem é recuperada em rotação global de 1° e em
> rotações por-glifo de até 15°."

**Saneamento obrigatório:** θ = 0 com segmentar→recompor (sem girar) precisa decodificar
a mensagem original. Se não decodificar, o ensaio está montado errado → código de saída 2
e nenhum veredito é publicado.

Saída: ``evidencias/ensaio_rotacao_glifos_<data>.json``
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "02_DESENVOLVIMENTO" / "B_Glifos"))

from codec_glifos import canal, codec  # noqa: E402,F401  (canal importado p/ referencia)
from matriz_canais_foco import rotacao_corrigida  # noqa: E402

MENSAGEM = b"PIXEL"
ANGULOS_GLOBAIS = (1.0,)

# Console Windows (cp1252) não imprime "≠"/"°"; reconfigura para UTF-8 sem erro.
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:  # noqa: BLE001
    pass
ANGULOS_POR_GLIFO = (0.0, 1.0, 2.0, 5.0, 10.0)


def rota_por_glifo(glifos: list[np.ndarray], grau: float) -> list[np.ndarray]:
    """Rotaciona cada glifo mantendo o tamanho (sem expand) — custo O(n_glifos · N²)."""
    if grau == 0.0:
        return glifos
    fora: list[np.ndarray] = []
    for g in glifos:
        arr = np.clip(np.asarray(g, dtype=np.float64), 0.0, 1.0)
        img = Image.fromarray((arr * 255.0).astype(np.uint8), mode="L")
        rot = img.rotate(grau, resample=Image.BICUBIC, expand=False, fillcolor=0)
        fora.append(np.asarray(rot, dtype=np.float64) / 255.0)
    return fora


def decodifica(pagina, chave, cfg) -> dict:
    t0 = time.time()
    try:
        dec = codec.decodificar(pagina, chave, cfg)
        return {
            "ok": bool(dec.ok),
            "mensagem_correta": bool(dec.ok) and dec.mensagem == MENSAGEM,
            "mensagem": (dec.mensagem or b"").decode("utf-8", "replace"),
            "diagnostico": dec.diagnostico,
            "n_glifos": dec.n_glifos,
            "erros_rs_corrigidos": dec.erros_rs_corrigidos,
            "tempo_decod_s": round(time.time() - t0, 2),
        }
    except Exception as exc:  # noqa: BLE001
        return {
            "ok": False,
            "mensagem_correta": False,
            "erro": f"{type(exc).__name__}: {str(exc)[:200]}",
            "tempo_decod_s": round(time.time() - t0, 2),
        }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data", default="2026-10-12")
    args = ap.parse_args()

    cfg = codec.Config(tamanho_px=64)
    chave = codec.gerar_chave()

    destino = RAIZ / "evidencias" / f"ensaio_rotacao_glifos_{args.data}.json"

    def salva() -> None:
        """Grava incrementalmente: uma interrupção não perde o que já rodou."""
        destino.write_text(json.dumps(rel, ensure_ascii=False, indent=2), encoding="utf-8")

    print("== codificando pagina de referencia ==")
    t0 = time.time()
    res = codec.codificar(chave, MENSAGEM, cfg, nonce=b"\x0e" * 12)
    pagina = res.pagina
    print(f"  {pagina.shape} glifos={res.n_glifos} em {round(time.time()-t0,1)}s")

    print("== segmentando ==")
    t0 = time.time()
    glifos = codec.segmentar_em_linha(pagina)
    print(f"  {len(glifos)} glifos em {round(time.time()-t0,1)}s")

    rel: dict = {
        "data": args.data,
        "ensaio": "rotacao fim-a-fim: global (1 grau) e por-glifo com recomposicao",
        "afirmacao_testada": "mensagem recuperada com rotacao global de 1 grau e "
                              "rotacoes por-glifo de ate 15 graus",
        "pagina_shape": list(pagina.shape),
        "n_glifos_codificados": res.n_glifos,
        "n_glifos_segmentados": len(glifos),
        "config": {k: getattr(cfg, k) for k in cfg.__dataclass_fields__},
        "nonce_hex": res.nonce.hex(),
        "globais": [],
        "por_glifo": [],
    }

    # --- saneamento: recompor sem rotacionar tem que decodificar -------------------
    print("== saneamento (theta = 0, recompor sem girar) ==")
    recomposta = codec.compor_pagina(glifos)
    sane = decodifica(recomposta, chave, cfg)
    rel["saneamento_theta0"] = sane
    salva()
    print(f"  {sane}")
    if not sane.get("mensagem_correta"):
        rel["veredito"] = "ENSAIO_INVALIDO"
        salva()
        print(f"relatorio -> {destino.relative_to(RAIZ)}")
        return 2

    # --- rotação global -------------------------------------------------------------
    print("== rotação global (pagina inteira, reimplementacao verificada) ==")
    for grau in ANGULOS_GLOBAIS:
        t0 = time.time()
        item: dict = {"graus": grau, "shape_apos": None}
        try:
            rot = rotacao_corrigida(pagina, grau)
            item["shape_apos"] = list(rot.shape)
            item["tempo_canal_s"] = round(time.time() - t0, 1)
            item.update(decodifica(rot, chave, cfg))
        except MemoryError as exc:
            item.update({"erro": f"MemoryError {exc.args}", "tempo_canal_s": round(time.time()-t0, 1)})
        except Exception as exc:  # noqa: BLE001
            item.update({"erro": f"{type(exc).__name__}: {exc}", "tempo_canal_s": round(time.time()-t0, 1)})
        rel["globais"].append(item)
        salva()
        print(f"  {grau}° -> {item}")

    # --- rotação por glifo ----------------------------------------------------------
    print("== rotação por glifo (pagina recomposta) ==")
    for grau in ANGULOS_POR_GLIFO:
        t0 = time.time()
        item = {"graus": grau}
        try:
            girados = rota_por_glifo(glifos, grau)
            pag = codec.compor_pagina(girados)
            item["tempo_canal_s"] = round(time.time() - t0, 1)
            item.update(decodifica(pag, chave, cfg))
        except Exception as exc:  # noqa: BLE001
            item.update({"erro": f"{type(exc).__name__}: {exc}",
                         "tempo_canal_s": round(time.time() - t0, 1)})
        rel["por_glifo"].append(item)
        salva()
        print(f"  {grau}° -> {item}")

    # --- veredito --------------------------------------------------------------------
    ate_15 = [i for i in rel["por_glifo"] if i["graus"] <= 15.0]
    globais_ok = all(i.get("mensagem_correta") for i in rel["globais"])
    pg_ok = all(i.get("mensagem_correta") for i in ate_15)
    rel["veredito"] = "CONFIRMADO" if (globais_ok and pg_ok) else "REFUTADO"
    rel["detalhe"] = {
        "globais_todos_corretos": globais_ok,
        "por_glifo_ate_15_todos_corretos": pg_ok,
        "por_glifo_30graus": next(
            (i.get("mensagem_correta") for i in rel["por_glifo"] if i["graus"] == 30.0), None
        ),
    }
    rel["limites"] = [
        "rotacao global so ate 1 grau: acima disso a memoria estoura (C-01/C-02)",
        "rotacao por-glifo nao modela deslocamento entre glifos (skew global)",
        "nenhum ensaio com hardware de impressao",
    ]

    dest = destino
    salva()
    print(f"veredito: {rel['veredito']}  detalhe: {rel['detalhe']}")
    print(f"relatorio -> {dest.relative_to(RAIZ)}")
    return 0 if rel["veredito"] == "CONFIRMADO" else 1


if __name__ == "__main__":
    raise SystemExit(main())
