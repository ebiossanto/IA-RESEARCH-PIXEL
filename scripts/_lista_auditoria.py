import json
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
d = json.load(open("evidencias/auditoria_codec_2026-10-12.json", encoding="utf-8"))
print("resumo:", d["resumo"], "| tempo:", d["tempo_total_s"], "s")
for it in d["itens"]:
    det = it["detalhe"] or {}
    extra = ""
    if it["id"] == "A-01":
        extra = str([c["veredito"] for c in det["casos"]])
    elif it["id"] == "A-02":
        extra = f"sha_iguais={det.get('sha_pagina_1') == det.get('sha_pagina_2')} nonces_iguais={det.get('nonces_iguais')}"
    elif it["id"] == "A-03":
        extra = str([(c["metodo"], c["veredito"]) for c in det["casos"]])
    elif it["id"] == "A-07":
        extra = f"enc!=mac={det.get('enc_eq_mac')} estavel={det.get('estavel')}"
    elif it["id"] == "A-08":
        extra = f"honrou_nonce={det.get('api_honrou_nonce_explicito')}"
    elif it["id"] == "A-09":
        extra = (f"massa_msg={det.get('massa_media_mensagem')} massa_ctrl="
                 f"{det.get('massa_media_controle')} disjuntos={det.get('intervalos_disjuntos')}")
    elif it["id"] == "A-10":
        extra = f"raster={det.get('rasterizacoes_antes_de_parar')}/{det.get('limite_do_harness')}"
    elif it["id"] in ("A-12", "A-13"):
        extra = (f"falhas={det.get('falhas')} fp={det.get('falsos_positivos')} "
                 f"rejeitados={det.get('rejeitados')} params={det.get('params')}")
    elif it["id"] == "A-11":
        extra = f"n_falhas={det.get('n_falhas')} tempo={det.get('tempo_s')}s"
    elif it["id"] in ("A-04", "A-05"):
        extra = f"ok={det.get('ok')} diag={det.get('diagnostico')} exc={det.get('excecao')}"
    elif it["id"] == "A-06":
        extra = f"ok={det.get('ok')}"
    print(f"  {it['id']}: {it['veredito']:<14} | {it['afirmacao'][:70]}")
    if extra:
        print(f"        {extra}")
print("achados:")
for a in d["achados"]:
    print("   ", a["severidade"], a["id"], "-", a["descricao"][:170])
print("limites declarados:", d.get("limites"))
