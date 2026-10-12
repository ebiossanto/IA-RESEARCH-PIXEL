import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
raiz = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(raiz / "02_DESENVOLVIMENTO" / "B_Glifos"))
from codec_glifos import reedsolomon as r  # noqa: E402

rs = r.ReedSolomon(64)
msg = bytes(range(32))
cod = rs.codificar(msg)

out = rs.decodificar(cod)
print("tipo saida:", type(out).__name__)
import dataclasses  # noqa: E402

if dataclasses.is_dataclass(out):
    print("  campos:", [(f.name, getattr(out, f.name)) for f in dataclasses.fields(out)])
else:
    print("  attrs:", {k: v for k, v in vars(out).items()})

# injeta k erros de cada vez
def injeta(cod, n_erros, xor=0xA5):
    b = bytearray(cod)
    passos = max(1, len(cod) // n_erros)
    for p in list(range(0, len(cod), passos))[:n_erros]:
        b[p] ^= xor
    return bytes(b)

def extrai(o):
    if dataclasses.is_dataclass(o):
        dados = {f.name: getattr(o, f.name) for f in dataclasses.fields(o)}
        return dados
    if isinstance(o, tuple):
        return {"tuple": o}
    return {"bruto": o}


for n_erros in (0, 1, 8, 16, 32, 33, 48):
    erro = injeta(cod, n_erros) if n_erros else cod
    try:
        o = rs.decodificar(erro)
        d = extrai(o)
        msg_devolvida = d.get("mensagem") if isinstance(d, dict) else None
        ok = (msg_devolvida == msg) if msg_devolvida is not None else (o == msg)
        print(f"  {n_erros:>2} erros -> {'CORRETO' if ok else 'ERRADO'} | {d if not ok else {k: d.get(k) for k in ('ok','erros_corrigidos','t') if k in d}}")
    except Exception as exc:  # noqa: BLE001
        print(f"  {n_erros:>2} erros -> {type(exc).__name__}: {str(exc)[:130]}")

# capacidade(k) para alguns k
for k in (32, 48, 64, 96):
    try:
        print(f"  capacidade({k}) =", rs.capacidade(k))
    except Exception as exc:  # noqa: BLE001
        print(f"  capacidade({k}) -> {type(exc).__name__}: {exc}")

# o que o codec usa? procura nos codigos do codec
import inspect  # noqa: E402
import codec_glifos.codec as cmod  # noqa: E402
consts = cmod.codificar.__code__.co_consts
print("consts de codec.codificar (estr):", [x for x in consts if isinstance(x, (int, float, str))][:40])
for nome, fn in vars(cmod).items():
    if callable(fn) and getattr(fn, "__module__", "").startswith("codec_glifos"):
        cc = getattr(fn, "__code__", None)
        if cc and "ReedSolomon" in str(cc.co_names):
            print("usa ReedSolomon:", nome, "| names:", cc.co_names)
        if cc and "nsimbolos" in str(cc.co_varnames):
            print("var nsimbolos:", nome)
