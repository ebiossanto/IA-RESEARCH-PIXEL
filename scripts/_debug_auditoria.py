import faulthandler
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
sys.path.insert(0, str(RAIZ / "scripts"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.stderr.reconfigure(encoding="utf-8", errors="replace")

# despeja o traceback de todas as threads se nao terminar em 180s
faulthandler.dump_traceback_later(180, exit=True)

import auditoria_codec as A  # noqa: E402

print("rodando main()...", flush=True)
sys.argv = ["auditoria_codec.py", "--rapido", "--data", "2026-10-12"]
rc = A.main()
print(f"main() retornou {rc}", flush=True)
raise SystemExit(rc)
