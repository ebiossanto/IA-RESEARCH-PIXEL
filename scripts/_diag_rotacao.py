import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
raiz = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(raiz / "02_DESENVOLVIMENTO" / "B_Glifos"))
from codec_glifos import canal  # noqa: E402


def pil_rot(g, graus, expand=True, fill=0, resample=Image.BICUBIC):
    arr = np.clip(np.asarray(g, dtype=np.float64), 0.0, 1.0)
    img = Image.fromarray((arr * 255.0).astype(np.uint8), mode="L")
    rot = img.rotate(graus, resample=resample, expand=expand, fillcolor=fill)
    return np.asarray(rot, dtype=np.float64) / 255.0


def delta(a, b):
    if a.shape != b.shape:
        return None
    return float(np.max(np.abs(a - b)))


# glifo assimetrico: disco + barra vertical fora do centro
g = np.zeros((64, 64), dtype=np.float64)
yy, xx = np.mgrid[0:64, 0:64]
g[((yy - 32) ** 2 + (xx - 32) ** 2) < 400] = 1.0
g[8:56, 30:34] = np.maximum(g[8:56, 30:34], 0.6)

orig = canal.rotacao(g, 5.0)
print("orig shape", orig.shape, "massa", round(float(orig.sum()), 4), "g massa", round(float(g.sum()), 4))
print("orig min/max", float(orig.min()), float(orig.max()))

cands = {
    "pil+5_bicubic": pil_rot(g, 5.0),
    "pil-5_bicubic": pil_rot(g, -5.0),
    "pil+5_bilinear": pil_rot(g, 5.0, resample=Image.BILINEAR),
    "pil-5_bilinear": pil_rot(g, -5.0, resample=Image.BILINEAR),
    "pil+5_near": pil_rot(g, 5.0, resample=Image.NEAREST),
    "pil-5_near": pil_rot(g, -5.0, resample=Image.NEAREST),
}
for k, v in cands.items():
    print(f"  {k:<18} shape={v.shape} delta={delta(orig, v)} massa={round(float(v.sum()),4)}")

# talvez a original normaliza (devolve float escalado)? compara apos normalizacao
for k, v in list(cands.items()):
    if orig.shape == v.shape:
        a, b = orig / max(orig.max(), 1e-9), v / max(v.max(), 1e-9)
        print(f"  norm {k:<15} delta={delta(a, b)}")

# inverte horizontal/vertical? transposta?
print("flipud:", delta(orig, orig[::-1, :]), "fliplr:", delta(orig, orig[:, ::-1]))
print("transposta igual shape?", orig.shape == orig.T.shape, delta(orig, orig.T) if orig.shape == orig.T.shape else "-")

# aplica duas vezes: rot(5) de rot(5) == rot(10)?
d2 = canal.rotacao(canal.rotacao(g, 5.0), 5.0)
print("composicao rot5+rot5 vs rot10:", delta(d2, canal.rotacao(g, 10.0)), d2.shape, canal.rotacao(g, 10.0).shape)

# linearidade: rot(a+b) == rot(a)+rot(b)? (nao deveria ser linear, so checagem)
print("massa por angulo:", [(a, round(float(canal.rotacao(g, a).sum()), 3)) for a in (1, 5, 10, 15, 30)])
