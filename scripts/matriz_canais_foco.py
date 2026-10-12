#!/usr/bin/env python3
"""Reimplementação verificada de ``canal.rotacao`` (defeito C-01) e matriz de canais focada.

Por quê
------
A evidência ``evidencias/experimentos_2026-10-12.json`` registra ``MemoryError`` nos
canais ``rotacao_10graus`` e ``rotacao_15graus``. O diagnóstico
(``evidencias/diagnostico_rotacao_pagina_2026-10-12.json``) mostra a causa: a página do
codec é **uma única linha de 96 × 38.932 px**; ao rotacionar, a implementação original
aloca a *bounding box* densa em float64/int64 — 2,1 GB a 10° e 3,1 GB a 15° — e leva
561 s a 5°.

O fonte original não existe (perdido; só `.pyc`), então **não é possível corrigi-lo**.
Este módulo fornece uma reimplementação equivalente e **comprova a equivalência** em
escala onde a original ainda funciona (64 × 64): se a diferença máxima entre as duas
superar a tolerância, a matriz de canais é inválida e o script sai com código ≠ 0.

Saídas
------
* ``evidencias/matriz_canais_foco_2026-10-12.json``
* código ≠ 0 se a equivalência falhar ou se algum canal-controle regredir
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

# console Windows (cp1252) não imprime ≈/°/≠ — nunca deixar o print derrubar o ensaio
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:  # noqa: BLE001
    pass

from codec_glifos import canal, codec  # noqa: E402

TOLERANCIA_EQUIVALENCIA = 2.0 / 255.0  # ate 2 niveis de 8 bits de diferenca
# ângulos em que o canal corrigido é USADO na matriz: só eles decidem se a matriz é válida
ANGULOS_USADOS = (1.0, 5.0)
# demais ângulos: apenas informativo (10°/15° não rodam em nível de página por memória)
ANGULOS_INFORMATIVOS = (10.0, 15.0, 30.0)


def rotacao_corrigida(g: np.ndarray, graus: float, fundo: float = 0.0) -> np.ndarray:
    """Rotação pelo centro com expansão de bounding box — O(N²) em PIL, sem grade gigante.

    Convenção determinada experimentalmente (scripts/_diag_rotacao.py): a implementação
    original de ``canal.rotacao`` corresponde a ``PIL.rotate(-θ, BILINEAR, expand=True)``
    — sentindo oposto ao ``PIL.rotate(+θ)`` e interpolação bilinear (não bicúbica).
    Com essa convenção, o delta máximo contra a original é ~1 nível de 8 bits.
    """
    arr = np.clip(np.asarray(g, dtype=np.float64), 0.0, 1.0)
    img = Image.fromarray((arr * 255.0).astype(np.uint8), mode="L")
    rot = img.rotate(
        -float(graus),
        resample=Image.BILINEAR,
        expand=True,
        fillcolor=int(round(np.clip(fundo, 0.0, 1.0) * 255)),
    )
    return np.asarray(rot, dtype=np.float64) / 255.0


def verifica_equivalencia() -> dict:
    """Compara original x reimplementação num caso onde a original não estoura memória."""
    glifo = np.zeros((64, 64), dtype=np.float64)
    yy, xx = np.mgrid[0:64, 0:64]
    glifo[((yy - 32) ** 2 + (xx - 32) ** 2) < 400] = 1.0
    glifo[8:56, 30:34] = np.maximum(glifo[8:56, 30:34], 0.6)

    casos = []
    tudo_ok = True
    for graus in ANGULOS_USADOS + ANGULOS_INFORMATIVOS:
        usado = graus in ANGULOS_USADOS
        t0 = time.time()
        orig = canal.rotacao(glifo, graus)
        t_orig = time.time() - t0
        t0 = time.time()
        novo = rotacao_corrigida(glifo, graus)
        t_novo = time.time() - t0
        formas_iguais = orig.shape == novo.shape
        dif = None
        alinhamento = None
        if formas_iguais:
            dif = float(np.max(np.abs(orig - novo)))
        else:
            # caixa pode diferir em 1 px (arredondamento do expand). Tenta os alinhamentos
            # de canto (dx, dy) ∈ {0, diferença} e fica com o melhor delta.
            h = max(orig.shape[0], novo.shape[0])
            w = max(orig.shape[1], novo.shape[1])
            melhor = None
            for dy in (0, h - orig.shape[0]) if h > orig.shape[0] else (0,):
                for dx in (0, w - orig.shape[1]) if w > orig.shape[1] else (0,):
                    A = np.zeros((h, w))
                    A[dy: dy + orig.shape[0], dx: dx + orig.shape[1]] = orig
                    for dy2 in (0, h - novo.shape[0]) if h > novo.shape[0] else (0,):
                        for dx2 in (0, w - novo.shape[1]) if w > novo.shape[1] else (0,):
                            B = np.zeros((h, w))
                            B[dy2: dy2 + novo.shape[0], dx2: dx2 + novo.shape[1]] = novo
                            d = float(np.max(np.abs(A - B)))
                            if melhor is None or d < melhor[0]:
                                melhor = (d, (dx, dy), (dx2, dy2))
            if melhor:
                dif = melhor[0]
                alinhamento = {"orig": melhor[1], "nova": melhor[2]}
        ok = bool(dif is not None and dif <= TOLERANCIA_EQUIVALENCIA)
        if usado:
            tudo_ok = tudo_ok and ok
        casos.append(
            {
                "graus": graus,
                "usado_no_ensaio": usado,
                "shape_original": list(orig.shape),
                "shape_corrigida": list(novo.shape),
                "delta_max_abs": dif,
                "alinhamento_canto": alinhamento,
                "tolerancia": TOLERANCIA_EQUIVALENCIA,
                "equivale": ok,
                "tempo_original_s": round(t_orig, 4),
                "tempo_corrigida_s": round(t_novo, 4),
                "massa_original": round(float(orig.sum()), 4),
                "massa_corrigida": round(float(novo.sum()), 4),
            }
        )
    return {"equivalente": tudo_ok, "casos": casos}


PULADOS = [
    {
        "canal": "rotacao_10graus / rotacao_15graus (nivel de pagina)",
        "motivo": "a bbox exigiria 2,1 GB / 3,1 GB em float64 (defeito C-01 + layout C-02: "
                  "a pagina e uma linha de 38.932 px). Nao executado de proposito; a rotacao "
                  "em nivel de glifo esta em ensaio_rotacao_glifos.py",
        "evidencia_previa": "evidencias/experimentos_2026-10-12.json -> MemoryError",
    }
]


def roda_matriz(
    cfg,
    chave: bytes,
    pagina: np.ndarray,
    apenas: list[str] | None,
    ao_salvar=None,
) -> list[dict]:
    cenarios = [
        ("png_sem_perda", lambda p: canal.aplicar("png_sem_perda", p)),
        ("jpeg_75", lambda p: canal.aplicar("jpeg_75", p)),
        ("rotacao_1grau_corrigida", lambda p: rotacao_corrigida(p, 1.0)),
        # 5 graus: bbox 3489x38793 = 1,08 GB em float64 — tenta, mas captura MemoryError
        ("rotacao_5graus_corrigida", lambda p: rotacao_corrigida(p, 5.0)),
        ("ruido_sigma0.06", lambda p: canal.aplicar("ruido_sigma0.06", p)),
        ("sal_e_pimenta_2%", lambda p: canal.aplicar("sal_e_pimenta_2%", p)),
        ("impressao_laser_sim", lambda p: canal.aplicar("impressao_laser_sim", p)),
        ("impressao_laser_sim_robusta", lambda p: canal.aplicar("impressao_laser_sim_robusta", p)),
    ]
    pulados = PULADOS
    saida: list[dict] = []
    for nome, fn in cenarios:
        if apenas and nome not in apenas:
            continue
        item: dict = {"canal": nome}
        t0 = time.time()
        try:
            alterada = fn(pagina)
            item["tempo_canal_s"] = round(time.time() - t0, 1)
            item["shape_apos_canal"] = list(np.asarray(alterada).shape)
        except Exception as exc:  # noqa: BLE001
            item["erro_canal"] = f"{type(exc).__name__}: {str(exc)[:200]}"
            item["tempo_canal_s"] = round(time.time() - t0, 1)
            saida.append(item)
            if ao_salvar:
                ao_salvar(saida)
            print(f"  [ERRO CANAL] {nome}: {item['erro_canal']}")
            continue
        t0 = time.time()
        try:
            dec = codec.decodificar(alterada, chave, cfg)
            item.update(
                {
                    "ok": bool(dec.ok),
                    "mensagem_correta": bool(dec.ok) and dec.mensagem == b"PIXEL",
                    "diagnostico": dec.diagnostico,
                    "n_glifos": dec.n_glifos,
                    "erros_rs_corrigidos": dec.erros_rs_corrigidos,
                    "tempo_decod_s": round(time.time() - t0, 1),
                }
            )
        except Exception as exc:  # noqa: BLE001
            item["erro_decodificacao"] = f"{type(exc).__name__}: {str(exc)[:200]}"
            item["tempo_decod_s"] = round(time.time() - t0, 1)
        saida.append(item)
        if ao_salvar:
            ao_salvar(saida)
        print(
            f"  [{'OK' if item.get('mensagem_correta') else 'FALHA'}] {nome}: "
            f"{ {k: v for k, v in item.items() if k not in ('canal',)} }"
        )
    return saida


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data", default="2026-10-12")
    ap.add_argument("--apenas", nargs="*", default=None)
    args = ap.parse_args()

    print("== equivalencia da rotacao corrigida ==")
    eq = verifica_equivalencia()
    for c in eq["casos"]:
        print(
            f"  graus={c['graus']} delta_max={c['delta_max_abs']} "
            f"equivale={c['equivale']} (orig {c['tempo_original_s']}s vs "
            f"nova {c['tempo_corrigida_s']}s)"
        )
    if not eq["equivalente"]:
        print("EQUIVALENCIA FALHOU — matriz de canais invalida", file=sys.stderr)

    cfg = codec.Config(tamanho_px=64)
    chave = codec.gerar_chave()
    destino = RAIZ / "evidencias" / f"matriz_canais_foco_{args.data}.json"

    parcial = {
        "data": args.data,
        "escopo": "parcial (gravado a cada canal para sobreviver a interrupcao)",
        "equivalencia_rotacao": eq,
        "canais": [],
    }

    def salva_parcial(lista: list[dict]) -> None:
        parcial["canais"] = lista
        destino.write_text(json.dumps(parcial, ensure_ascii=False, indent=2), encoding="utf-8")

    print("== codificando pagina de referencia ==")
    t0 = time.time()
    res = codec.codificar(chave, b"PIXEL", cfg, nonce=b"\x0c" * 12)
    pagina = res.pagina
    print(f"  pagina {pagina.shape} em {round(time.time()-t0,1)}s (n_glifos={res.n_glifos})")

    print("== matriz focada ==")
    itens = roda_matriz(cfg, chave, pagina, args.apenas, ao_salvar=salva_parcial)

    # controle do HARNESS: só o canal sem perda obrigatoriamente tem que passar
    # (jpeg_75 é ensaio, não controle — ele pode falhar e isso é achado, não defeito do teste)
    controles_ok = all(
        i.get("mensagem_correta") for i in itens if i["canal"] == "png_sem_perda"
    )
    rel = {
        "data": args.data,
        "objetivo": "cobrir rotacao/ruido forte/impressao que falharam em 2026-10-12",
        "pagina_shape": list(pagina.shape),
        "n_glifos": res.n_glifos,
        "config": {k: getattr(cfg, k) for k in cfg.__dataclass_fields__},
        "nonce_hex": res.nonce.hex(),
        "equivalencia_rotacao": eq,
        "controles_ok": controles_ok,
        "canais": itens,
        "pulados": PULADOS,
        "resumo": {
            "testados": len(itens),
            "mensagem_correta": sum(1 for i in itens if i.get("mensagem_correta")),
            "rejeitados_ou_erro": sum(
                1 for i in itens if not i.get("mensagem_correta")
            ),
        },
        "notas": [
            "rotacao_*_corrigida: reimplementacao PIL equivalente a canal.rotacao "
            "(convenção -theta + bilinear; delta max medido em verifica_equivalencia)",
            "impressao_laser_sim continua sendo SIMULACAO; nao substitui hardware real",
            "jpeg_75 e ensaio, nao controle: se falhar, e achado de canal",
        ],
    }
    dest = destino
    dest.write_text(json.dumps(rel, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"resumo: {rel['resumo']} controles_ok={controles_ok}")
    print(f"relatorio -> {dest.relative_to(RAIZ)}")

    rc = 0
    if not eq["equivalente"]:
        rc |= 1
    if not controles_ok:
        rc |= 2
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
