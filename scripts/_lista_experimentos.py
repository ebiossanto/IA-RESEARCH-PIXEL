import json
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
d = json.load(open("evidencias/experimentos_2026-10-12.json", encoding="utf-8"))
b = d["experimentos_B_C"]
print("chaves:", sorted(b.keys()))
for c in b.get("canais", []):
    nome = c.get("canal")
    d2 = c.get("D2_mahalanobis") or {}
    d1 = c.get("D1_euclidiano") or {}
    ok = c.get("ok", d2.get("ok"))
    print(
        f"  {nome:26} ok={str(ok):5} glifos={c.get('n_glifos')} "
        f"ber_pre_rs={d2.get('ber_simbolo_pre_rs')} "
        f"msg={d2.get('mensagem_correta', d2.get('ok'))} | "
        f"{str(d2.get('diagnostico') or c.get('erro') or '')[:60]}"
    )
print("resumo D2:", b.get("resumo_D2_mahalanobis"))
