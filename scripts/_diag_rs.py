import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
raiz = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(raiz / "02_DESENVOLVIMENTO" / "B_Glifos"))
from codec_glifos import reedsolomon as r  # noqa: E402

rs = r.ReedSolomon(64)
print("atributos:", {k: v for k, v in vars(rs).items() if not k.startswith("_")})
c = r.ReedSolomon.capacidade.__code__
print("capacidade args:", c.co_varnames[: c.co_argcount], "| doc:", (r.ReedSolomon.capacidade.__doc__ or "")[:200])

for tam in (32, 48, 32):
    msg = bytes(range(tam))
    try:
        cod = rs.codificar(msg)
        print(f"  codificar({tam} B) -> {len(cod)} B")
    except Exception as exc:  # noqa: BLE001
        print(f"  codificar({tam} B) -> {type(exc).__name__}: {exc}")

msg = bytes(range(32))
cod = rs.codificar(msg)
print("n codeword:", len(cod), "| msg:", len(msg))

def injeta(cod, n_erros):
    b = bytearray(cod)
    passos = max(1, len(cod) // n_erros)
    pos = list(range(0, len(cod), passos))[:n_erros]
    for p in pos:
        b[p] ^= 0xA5
    return bytes(b), pos

for n_erros in (8, 15, 16, 17, 20, 32):
    erro, pos = injeta(cod, n_erros)
    try:
        out = rs.decodificar(erro)
        ok = out == msg
        print(f"  {n_erros:>2} erros -> decodificou {'CORRETO' if ok else 'ERRADO (falso positivo!)'}")
    except Exception as exc:  # noqa: BLE001
        print(f"  {n_erros:>2} erros -> {type(exc).__name__}: {str(exc)[:120]}")

try:
    print("capacidade():", rs.capacidade())
except Exception as exc:  # noqa: BLE001
    print("capacidade() ->", type(exc).__name__, exc)
