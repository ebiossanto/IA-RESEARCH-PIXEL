"""Analisa (e tenta reproduzir) o defeito de ``canal.rotacao`` encontrado na execução de 2026-10-12.

A evidência ``evidencias/experimentos_2026-10-12.json`` registra ``MemoryError`` nos quatro
canais de rotação, com formas impossíveis (ex.: ``(38932, 38932)``). Este script:

1. desmonta ``codec_glifos.canal.rotacao`` (bytecode preservado) para mostrar a causa;
2. reproduz o defeito com um array pequeno, medindo a forma alocada;
3. compara com uma implementação de referência (mesma convenção de ``cv2/PIL``) para
   mostrar o custo correto.

Saída: relatório JSON em ``evidencias/diagnostico_rotacao_2026-10-12.json``.
"""
from __future__ import annotations

import dis
import io
import json
import sys
import time
import traceback
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "02_DESENVOLVIMENTO" / "B_Glifos"))

from codec_glifos import canal  # noqa: E402


def desmonta() -> str:
    buf = io.StringIO()
    dis.dis(canal.rotacao, file=buf)
    return buf.getvalue()


def mede_alocacao() -> dict:
    """Chama rotacao com array pequeno e captura a forma tentada."""
    rng = np.random.default_rng(20261011)
    g = np.zeros((64, 64), dtype=np.float64)
    g[16:48, 20:44] = 1.0
    origem = {"shape": list(g.shape), "dtype": str(g.dtype)}
    try:
        saida = canal.rotacao(g, 5.0)
        return {
            "origem": origem,
            "resultado": "sem_erro",
            "shape_saida": list(saida.shape),
            "shape_saida_esperado_aprox": [int(np.ceil(64 * 1.4142)), int(np.ceil(64 * 1.4142))],
        }
    except MemoryError as exc:
        forma = None
        try:
            forma = list(exc.args[0]) if exc.args else None
        except Exception:  # pragma: no cover
            forma = None
        return {
            "origem": origem,
            "resultado": "MemoryError",
            "args": [str(a) for a in exc.args],
            "forma_tentada": forma,
            "bytes_tentados": int(np.prod(forma) * 8) if forma and len(forma) == 2 else None,
        }
    except Exception as exc:  # pragma: no cover
        return {
            "origem": origem,
            "resultado": type(exc).__name__,
            "args": [str(a) for a in exc.args],
            "traceback": traceback.format_exc().splitlines()[-6:],
        }


def referencia_rotacao(g: np.ndarray, graus: float, fundo: float = 0.0) -> np.ndarray:
    """Referência: rotação pelo centro com a mesma convenção de signo, O(N^2)."""
    from PIL import Image

    altura, largura = g.shape
    img = Image.fromarray((np.clip(g, 0, 1) * 255).astype(np.uint8), mode="L")
    rot = img.rotate(graus, resample=Image.BICUBIC, expand=False, fillcolor=0)
    return np.asarray(rot, dtype=np.float64) / 255.0


def main() -> int:
    rel: dict = {
        "gerado_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "defeito": "C-01 canal.rotacao alocando matriz quadrada gigante",
        "bytecode_rotacao": desmonta(),
        "reproducao": mede_alocacao(),
    }
    g = np.zeros((64, 64), dtype=np.float64)
    g[16:48, 20:44] = 1.0
    t0 = time.time()
    ref = referencia_rotacao(g, 5.0)
    rel["referencia_pil"] = {
        "shape": list(ref.shape),
        "massa_origem": float(g.sum()),
        "massa_apos": float(ref.sum()),
        "tempo_s": round(time.time() - t0, 4),
        "nota": "massa deve se conservar dentro de ~5% para rotação de 5 graus sem perda de borda",
    }
    dest = RAIZ / "evidencias" / "diagnostico_rotacao_2026-10-12.json"
    dest.write_text(json.dumps(rel, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in rel.items() if k != "bytecode_rotacao"},
                     ensure_ascii=False, indent=2))
    print(f"relatorio -> {dest.relative_to(RAIZ)}")
    return 0 if rel["reproducao"]["resultado"] == "MemoryError" else 1


if __name__ == "__main__":
    raise SystemExit(main())
