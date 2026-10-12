import inspect
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
raiz = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(raiz / "02_DESENVOLVIMENTO" / "B_Glifos"))
from codec_glifos import canal  # noqa: E402

# sem fonte: inspeciona as constantes do bytecode (sourceless)
consts = sorted(
    {
        c
        for fn in [canal] + [v for v in vars(canal).values() if callable(v)]
        for c in getattr(getattr(fn, "__code__", None), "co_consts", ()) or ()
        if isinstance(c, str) and len(c) < 40
    }
)
print("strings no bytecode de canal:", consts)
funcoes = [n for n, o in vars(canal).items() if callable(o) and not n.startswith("__")]
print("funções:", funcoes)
aplicar = getattr(canal, "aplicar", None)
if aplicar:
    print("aplicar.__code__.co_consts:", aplicar.__code__.co_consts)
    print("aplicar.__doc__:", (aplicar.__doc__ or "")[:400])
