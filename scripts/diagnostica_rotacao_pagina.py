"""Reproduz a falha dos canais de rotação sobre a página real do codec.

A evidência de 2026-10-12 mostra ``MemoryError`` em ``rotacao_*`` sobre a página do
Experimento B/C. Este script gera a mesma página (configuração idem) e mede:

* forma da página;
* forma que ``canal.rotacao`` tenta alocar (capturada via ``MemoryError``);
* tempo e memória de uma rotação de referência (PIL) para a mesma página.

Saída: ``evidencias/diagnostico_rotacao_pagina_2026-10-12.json``.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "02_DESENVOLVIMENTO" / "B_Glifos"))

from codec_glifos import canal, codec  # noqa: E402


def main() -> int:
    # mesma configuração registrada em evidencias/experimentos_2026-10-12.json
    cfg = codec.Config(tamanho_px=64)
    chave = codec.gerar_chave()
    t0 = time.time()
    res = codec.codificar(chave, b"PIXEL", cfg, nonce=b"\n" * 12)
    pagina = res.pagina
    rel = {
        "config": {k: getattr(cfg, k) for k in cfg.__dataclass_fields__},
        "pagina_shape": list(pagina.shape),
        "pagina_dtype": str(pagina.dtype),
        "pagina_massa": float(pagina.sum()),
        "codificar_tempo_s": round(time.time() - t0, 3),
        "rotacoes": [],
    }
    for graus in (1.0, 5.0, 10.0, 15.0):
        item: dict = {"graus": graus}
        t1 = time.time()
        try:
            saida = canal.rotacao(pagina, graus)
            item.update(
                {
                    "resultado": "sem_erro",
                    "shape": list(saida.shape),
                    "massa": float(saida.sum()),
                    "tempo_s": round(time.time() - t1, 3),
                }
            )
        except MemoryError as exc:
            forma = None
            try:
                forma = list(exc.args[0]) if exc.args else None
            except Exception:
                forma = None
            item.update(
                {
                    "resultado": "MemoryError",
                    "forma_tentada": forma,
                    "bytes_tentados": int(np.prod(forma) * 8) if forma and len(forma) == 2 else None,
                }
            )
        except Exception as exc:
            item.update({"resultado": type(exc).__name__, "args": [str(a) for a in exc.args]})
        rel["rotacoes"].append(item)

    # referência PIL
    t2 = time.time()
    ref = canal.rotacao(pagina, 0.0)
    rel["rot0_referencia"] = {
        "shape": list(ref.shape),
        "tempo_s": round(time.time() - t2, 3),
    }

    dest = RAIZ / "evidencias" / "diagnostico_rotacao_pagina_2026-10-12.json"
    dest.write_text(json.dumps(rel, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: rel[k] for k in ("pagina_shape", "rotacoes")}, ensure_ascii=False, indent=2))
    print(f"relatorio -> {dest.relative_to(RAIZ)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
