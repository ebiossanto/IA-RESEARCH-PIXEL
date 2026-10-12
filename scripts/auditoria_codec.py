#!/usr/bin/env python3
"""Auditoria de segurança (interna, reproducível) do codec de glifos/Bézier.

Cada item é uma **afirmação falsificável**: o script tenta derrubá-la e registra PASS,
FAIL ou ERRO_DE_IMPLEMENTACAO. Nada aqui é "opinião"; é execução.

Escopo honesto
--------------
Isto **não** substitui revisão criptográfica independente (item que continua aberto).
Quem executa é o próprio desenvolvedor do repositório, a análise é sobre bytecode
recuperado e a chave de assinatura é auto-emitida. O dossiê correspondente
(``05_PRODUCAO_E_CERTIFICACAO/REVISAO_CRIPTOGRAFICA_E_SEGURANCA.md``) explica o que
ainda depende de terceiro.

Saída: ``evidencias/auditoria_codec_<data>.json`` e código de saída != 0 se algum item
não for PASS.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import traceback
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "02_DESENVOLVIMENTO" / "B_Glifos"))

from codec_glifos import bezier, canal, codec, gf256, reedsolomon  # noqa: E402

RESULTADOS: list[dict] = []
ACHADOS: list[dict] = []


def reg(cid: str, afirmacao: str, metodo: str, veredito: str, detalhe: dict) -> None:
    RESULTADOS.append(
        {
            "id": cid,
            "afirmacao": afirmacao,
            "metodo": metodo,
            "veredito": veredito,
            "detalhe": detalhe,
        }
    )
    print(f"[{veredito:<16}] {cid}: {afirmacao}")


def achado(sev: str, cid: str, texto: str) -> None:
    ACHADOS.append({"severidade": sev, "id": cid, "descricao": texto})
    print(f"   ACHADO {sev}: {texto}")


def _seguro(fn, *a, **kw):
    """Executa e converte exceção em resultado controlado."""
    try:
        return True, fn(*a, **kw)
    except Exception as exc:  # noqa: BLE001
        return False, {"excecao": type(exc).__name__, "mensagem": str(exc)[:300]}


def pagina_de(cfg, chave: bytes, msg: bytes, nonce: bytes | None = None):
    return codec.codificar(chave, msg, cfg, nonce=nonce)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="2026-10-12")
    ap.add_argument("--rapido", action="store_true", help="config reduzida (testes de fumaça)")
    args = ap.parse_args()

    cfg = codec.Config(**({"tamanho_px": 48, "supersampling": 2} if args.rapido else {}))
    t_total = time.time()
    chave = codec.gerar_chave()
    chave_errada = codec.gerar_chave()

    # ---- A-01 round trip -------------------------------------------------------------
    ok_rts = []
    for msg in (b"P", b"PIXEL", b"mensagem um pouco maior para exercitar varios blocos"):
        ok1, res = _seguro(codec.codificar, chave, msg, cfg, nonce=b"\x01" * 12)
        if not ok1:
            ok_rts.append((msg, "codificar_falhou", res))
            continue
        ok2, dec = _seguro(codec.decodificar, res.pagina, chave, cfg)
        ok_rts.append(
            (
                msg,
                "PASS" if (ok2 and dec.ok and dec.mensagem == msg) else "FAIL",
                {"ok": getattr(dec, "ok", None), "diagnostico": getattr(dec, "diagnostico", None)},
            )
        )
    falhas = [r for r in ok_rts if r[1] != "PASS"]
    reg(
        "A-01",
        "decodificar(codificar(m, chave), chave) devolve m exatamente",
        "3 mensagens de tamanhos distintos, nonce fixo",
        "PASS" if not falhas else "FAIL",
        {"casos": [{"msg": m.decode('utf-8','replace'), "veredito": v, "det": d} for m, v, d in ok_rts]},
    )

    # ---- A-02 determinismo ----------------------------------------------------------
    okd1, r1 = _seguro(pagina_de, cfg, chave, b"PIXEL", b"\x02" * 12)
    okd2, r2 = _seguro(pagina_de, cfg, chave, b"PIXEL", b"\x02" * 12)
    det = False
    d2: dict = {}
    if okd1 and okd2:
        det = np.array_equal(r1.pagina, r2.pagina)
        d2 = {
            "nonce_1": r1.nonce.hex(),
            "nonce_2": r2.nonce.hex(),
            "nonces_iguais": r1.nonce == r2.nonce,
            "sha_pagina_1": _sha(r1.pagina),
            "sha_pagina_2": _sha(r2.pagina),
            "n_glifos": [r1.n_glifos, r2.n_glifos],
        }
        if not det and r1.nonce != r2.nonce:
            achado("INFO", "A-02",
                   "codificar gera nonce NOVO a cada chamada mesmo com nonce explicito; "
                   "a pagina nao e repitivel, mas a decodificacao usa o nonce retornado")
    reg(
        "A-02",
        "mesma chave + mesma mensagem + mesmo nonce => mesmos bytes de pagina",
        "comparacao byte a byte de duas codificacoes",
        "PASS" if det else "FAIL",
        d2,
    )

    # ---- A-03 chave errada ----------------------------------------------------------
    ok3, pagina = _seguro(pagina_de, cfg, chave, b"PIXEL", b"\x03" * 12)
    verdicts = []
    if ok3:
        for metodo in ("mahalanobis", "euclidiano"):
            okd, dec = _seguro(codec.decodificar, pagina, chave_errada, cfg, metodo=metodo)
            if not okd:
                verdicts.append((metodo, "PASS", {"excecao": dec["excecao"]}))
            else:
                aceito = bool(dec.ok)
                mensagem_diferente = aceito and dec.mensagem != b"PIXEL"
                verdicts.append(
                    (
                        metodo,
                        "FAIL" if mensagem_diferente else ("PASS" if not aceito else "NAO_DEFINIDO"),
                        {"ok": dec.ok, "mensagem": (dec.mensagem or b"")[:40].decode("utf-8", "replace"),
                         "diagnostico": dec.diagnostico},
                    )
                )
    reg(
        "A-03",
        "com chave errada o codec nunca entrega uma mensagem errada em silencio",
        "codificacao autenticada (AES-GCM) deve falhar fechada",
        "PASS" if verdicts and all(v[1] == "PASS" for v in verdicts) else "FAIL",
        {"casos": [{"metodo": m, "veredito": v, "det": d} for m, v, d in verdicts]},
    )

    # ---- A-04 truncamento -----------------------------------------------------------
    ok4, res4 = _seguro(pagina_de, cfg, chave, b"PIXEL", b"\x04" * 12)
    v4 = "NAO_EXECUTADO"
    d4 = {}
    if ok4:
        pg = res4.pagina
        # a pagina e UMA linha de glifos (96 x 38932): cortar colunas remove o fim da linha
        truncada = pg[:, : max(4, int(pg.shape[1] * 0.6))]
        okd, dec = _seguro(codec.decodificar, truncada, chave, cfg)
        if okd:
            silencioso = bool(dec.ok) and dec.mensagem != b"PIXEL"
            v4 = "FAIL" if silencioso else "PASS"
            d4 = {"ok": dec.ok, "diagnostico": dec.diagnostico}
        else:
            v4 = "PASS"
            d4 = {"excecao": dec["excecao"]}
    reg("A-04", "pagina truncada e rejeitada (falha fechada)",
        "corta 40% da largura (fim da linha de glifos) e tenta decodificar", v4, d4)

    # ---- A-05 adulteracao local -----------------------------------------------------
    ok5, res5 = _seguro(pagina_de, cfg, chave, b"PIXEL", b"\x05" * 12)
    v5, d5 = "NAO_EXECUTADO", {}
    if ok5:
        pg5 = res5.pagina
        adulterada = pg5.copy()
        y0 = int(adulterada.shape[0] * 0.35)
        adulterada[y0 : y0 + 8, :] = np.clip(1.0 - adulterada[y0 : y0 + 8, :], 0, 1)
        okd, dec = _seguro(codec.decodificar, adulterada, chave, cfg)
        if okd:
            silencioso = bool(dec.ok) and dec.mensagem != b"PIXEL"
            v5 = "FAIL" if silencioso else "PASS"
            d5 = {"ok": dec.ok, "diagnostico": dec.diagnostico,
                  "erros_rs": dec.erros_rs_corrigidos}
        else:
            v5 = "PASS"
            d5 = {"excecao": dec["excecao"]}
    reg("A-05", "adulteracao de faixa de pixels nao produz mensagem falsa",
        "inverte uma faixa de 8 linhas e decodifica", v5, d5)

    # ---- A-06 lixo / ruido puro -----------------------------------------------------
    rng = np.random.default_rng(20261011)
    lixo = rng.random((400, 400))
    okd, dec = _seguro(codec.decodificar, lixo, chave, cfg)
    if okd:
        v6 = "FAIL" if bool(dec.ok) else "PASS"
        d6 = {"ok": dec.ok, "diagnostico": dec.diagnostico}
    else:
        v6, d6 = "PASS", {"excecao": dec["excecao"]}
    reg("A-06", "imagem aleatoria nunca decodifica como mensagem valida",
        "400x400 de ruido uniforme", v6, d6)

    # ---- A-07 separacao de dominios --------------------------------------------------
    k_enc, k_mac = codec.derivar_chaves(b"\x7f" * 32)
    k_enc2, k_mac2 = codec.derivar_chaves(b"\x7f" * 32)
    distinto = k_enc != k_mac and k_enc == k_enc2 and k_mac == k_mac2 and len(k_enc) == 32
    reg("A-07", "HKDF separa dominios (enc != mac) e e deterministica",
        "derivar_chaves duas vezes com a mesma mestra", "PASS" if distinto else "FAIL",
        {"len_enc": len(k_enc), "len_mac": len(k_mac), "enc_eq_mac": k_enc == k_mac,
         "estavel": k_enc == k_enc2})

    # ---- A-08 reuso de nonce ---------------------------------------------------------
    ok8a, pa = _seguro(pagina_de, cfg, chave, b"AAA", b"\x08" * 12)
    ok8b, pb = _seguro(pagina_de, cfg, chave, b"BBB", b"\x08" * 12)
    if ok8a and ok8b:
        nonce_fornecido = b"\x08" * 12
        honrou = (pa.nonce == nonce_fornecido) and (pb.nonce == nonce_fornecido)
        iguais = np.array_equal(pa.pagina, pb.pagina)
        d8 = {
            "nonce_fornecido": nonce_fornecido.hex(),
            "nonce_retornado_1": pa.nonce.hex(),
            "nonce_retornado_2": pb.nonce.hex(),
            "api_honrou_nonce_explicito": honrou,
            "paginas_identicas": iguais,
        }
        if not honrou:
            v8 = "NAO_APLICAVEL"
            achado("INFO", "A-08",
                   "codificar ignora o nonce fornecido e emite um nonce novo a cada chamada "
                   "(reuso de nonce nao acontece por essa via; o nonce efetivo vem em "
                   "ResultadoCodificacao.nonce)")
        elif iguais:
            v8 = "FAIL"
            achado("ALTO", "A-08",
                   "a API aceitou o MESMO nonce para duas mensagens diferentes com a mesma "
                   "chave: reuso de nonce em AEAD e falha grave de criptografia")
        else:
            v8 = "PASS"
    else:
        v8, d8 = "NAO_EXECUTADO", {}
    reg("A-08", "nonce reutilizado nao faz duas mensagens colidirem na pagina",
        "codificar 'AAA' e 'BBB' com o mesmo nonce explicito", v8, d8)

    # ---- A-09 indistinguibilidade (fumaca, N=4) --------------------------------------
    stats_msg, stats_ctrl = [], []
    for i in range(4):
        nonce = bytes([10 + i]) * 12
        okm, res_m = _seguro(codec.codificar, chave, f"m{i}".encode(), cfg, nonce=nonce)
        if not okm:
            continue
        stats_msg.append(_stats(res_m.pagina))
        # controle com o MESMO numero de glifos, sem modulacao (delta = 0)
        ctrl = _pagina_controle(cfg, res_m.n_glifos)
        if ctrl is not None:
            stats_ctrl.append(_stats(ctrl))
    if stats_msg and stats_ctrl:
        # classificador ingenuo por massa de tinta (media global)
        m_msg = [s["massa"] for s in stats_msg]
        m_ctrl = [s["massa"] for s in stats_ctrl]
        separado = min(m_msg) > max(m_ctrl) or max(m_msg) < min(m_ctrl)
        v9 = "REFUTADO" if separado else "PASS_NAO_REFUTADO"
        d9 = {"massa_media_mensagem": round(float(np.mean(m_msg)), 4),
              "massa_media_controle": round(float(np.mean(m_ctrl)), 4),
              "intervalos_disjuntos": separado}
        if separado:
            achado("ALTO", "A-09", "uma estatica ingenua (massa de tinta) separa pagina "
                                   "esteganografica da pagina de controle: nao afirmar "
                                   "indistinguibilidade")
    else:
        v9, d9 = "NAO_EXECUTADO", {"n_msg": len(stats_msg), "n_ctrl": len(stats_ctrl)}
    reg("A-09", "pagina codificada nao e separavel da controle por estatistica trivial",
        "massa de tinta (soma de pixels) em 4 pares mensagem/controle", v9, d9)

    # ---- A-10 capacidade (guardado: procura checagem ANTES da rasterizacao) ----------
    # Motivo da guarda: sem ela, codificar(20.000 B) rasteriza ~160.000 glifos (40+ min)
    # e nunca acusa erro de capacidade — ou seja, o proprio teste prova a ausencia de
    # fail-fast. O harness corta apos LIMITE_RASTER chamadas e classifica o resultado.
    LIMITE_RASTER = 50
    contador = {"n": 0}
    raster_original = bezier.rasterizar_glifo

    class _CorteDoHarness(Exception):
        pass

    def _raster_guardado(*a, **kw):
        contador["n"] += 1
        if contador["n"] > LIMITE_RASTER:
            raise _CorteDoHarness(f"corte do harness apos {LIMITE_RASTER} rasterizacoes")
        return raster_original(*a, **kw)

    bezier.rasterizar_glifo = _raster_guardado
    try:
        ok10, res10 = _seguro(codec.codificar, chave, b"X" * 20000, cfg, nonce=b"\x0a" * 12)
    finally:
        bezier.rasterizar_glifo = raster_original

    d10 = {
        "rasterizacoes_antes_de_parar": contador["n"],
        "limite_do_harness": LIMITE_RASTER,
    }
    if ok10:
        v10 = "PASS"
        d10.update({"codificou": True, "n_glifos": res10.n_glifos,
                    "nota": "capacidade e flexivel: a pagina cresce com a mensagem"})
        achado("INFO", "A-10", "nao ha teto rigido de capacidade: a pagina cresce com a "
                               "mensagem (ver n_glifos) — a alegacao de 'limite de pagina' "
                               "nao se aplica como descrito")
    elif contador["n"] >= LIMITE_RASTER:
        v10 = "REFUTADO"
        d10.update({"excecao": res10.get("excecao"), "mensagem": res10.get("mensagem")})
        achado("BAIXO", "A-10",
               "mensagens acima da capacidade NAO falham antes da rasterizacao: codificar "
               "de 20.000 bytes comecou a rasterizar glifos (custo linear no tamanho) ate o "
               "harness cortar. Risco: CPU/memoria proporcionais ao tamanho da mensagem "
               "sem checagem previa (DoS se a mensagem vier de usuario sem limite)")
    else:
        v10 = "PASS"
        d10.update({"excecao": res10.get("excecao"), "mensagem": res10.get("mensagem")})
    reg("A-10", "mensagem acima da capacidade falha explicitamente ANTES de rasterizar",
        f"20.000 bytes com guarda de {LIMITE_RASTER} rasterizacoes", v10, d10)

    # ---- A-11/12/13 algebra (independente da suíte) ------------------------------------
    t0 = time.time()
    falhas_gf = []
    # produto * inverso == 1 para todo a != 0; soma = XOR; coerencia com a referencia
    for a in range(1, 256):
        if gf256.mul(a, gf256.inv(a)) != 1:
            falhas_gf.append(f"mul_inv({a})")
    for a in range(256):
        for b_ in range(256):
            if gf256.add(a, b_) != (a ^ b_):
                falhas_gf.append(f"add({a},{b_})")
                break
        if len(falhas_gf) > 20:
            break
    reg("A-11", "GF(256): a*inv(a)=1 e soma = XOR para todo par",
        "varredura exaustiva 256 (x) 256", "PASS" if not falhas_gf else "FAIL",
        {"falhas": falhas_gf[:10], "n_falhas": len(falhas_gf),
         "tempo_s": round(time.time() - t0, 2)})

    # A-12/A-13 na configuração REAL do codec: paridade = nsimbolos_paridade, k = k_rs,
    # t = paridade/2 (verificado empiricamente em scripts/_diag_rs2.py: 32 erros corrigidos,
    # 33 rejeitados). API: ReedSolomon(nsimbolos) → codificar(mensagem) = [msg | paridade],
    # decodificar() → ResultadoCorrecao(ok, palavra, erros_detectados, veredito).
    nsimb = int(cfg.nsimbolos_paridade)
    k_msg = int(cfg.k_rs)
    t_rs = nsimb // 2
    n_palavra = k_msg + nsimb
    rs = reedsolomon.ReedSolomon(nsimb)
    t0 = time.time()
    rng_rs = np.random.default_rng(20261011)
    falhas_rs = []
    for i in range(200):
        palavra = bytes(int(x) for x in rng_rs.integers(0, 256, size=k_msg))
        codificada = rs.codificar(palavra)
        if len(codificada) != n_palavra:
            falhas_rs.append({"i": i, "tipo": "tamanho_errado",
                              "esperado": n_palavra, "obtido": len(codificada)})
            continue
        erro = bytearray(codificada)
        for p in rng_rs.choice(n_palavra, size=t_rs, replace=False):
            erro[p] ^= 1
        ok_rs, res = _seguro(rs.decodificar, bytes(erro))
        if not ok_rs:
            falhas_rs.append({"i": i, "tipo": "excecao", "det": res})
            continue
        palavra_devolvida = bytes(res.palavra[:k_msg]) if res.palavra else None
        if not res.ok or palavra_devolvida != palavra:
            falhas_rs.append({"i": i, "tipo": "nao_corrigiu", "ok": res.ok,
                              "erros_detectados": res.erros_detectados,
                              "veredito": res.veredito})
    reg("A-12", f"Reed-Solomon corrige t={t_rs} erros em ({n_palavra},{k_msg})",
        f"200 palavras aleatorias com t={t_rs} erros injetados",
        "PASS" if not falhas_rs else "FAIL",
        {"falhas": len(falhas_rs), "amostra_falhas": falhas_rs[:3],
         "params": {"k": k_msg, "nsimbolos_paridade": nsimb, "n_palavra": n_palavra,
                    "t": t_rs},
         "tempo_s": round(time.time() - t0, 2)})

    # acima de t: deve REJEITAR (nao corrigir para palavra errada)
    t0 = time.time()
    falso_positivo = 0
    rejeitados = 0
    n_tent = 50
    for _ in range(n_tent):
        palavra = bytes(int(x) for x in rng_rs.integers(0, 256, size=k_msg))
        codificada = rs.codificar(palavra)
        erro = bytearray(codificada)
        for p in rng_rs.choice(n_palavra, size=t_rs + 1, replace=False):
            erro[p] ^= 1
        ok_rs, res = _seguro(rs.decodificar, bytes(erro))
        if not ok_rs or not getattr(res, "ok", False):
            rejeitados += 1
            continue
        palavra_devolvida = bytes(res.palavra[:k_msg]) if res.palavra else None
        if palavra_devolvida != palavra:
            falso_positivo += 1
    reg("A-13", f"acima de t={t_rs} erros, RS nao devolve palavra errada em silencio",
        f"{n_tent} palavras com t+1={t_rs + 1} erros",
        "PASS" if falso_positivo == 0 else "FAIL",
        {"falsos_positivos": falso_positivo, "rejeitados": rejeitados,
         "tentativas": n_tent, "tempo_s": round(time.time() - t0, 2)})

    # ---- relatório --------------------------------------------------------------------
    rel = {
        "data": args.data,
        "escopo": "auditoria interna reproducivel do codec_glifos (bytecode recuperado)",
        "config": {k: getattr(cfg, k) for k in cfg.__dataclass_fields__},
        "itens": RESULTADOS,
        "achados": ACHADOS,
        "resumo": {
            "total": len(RESULTADOS),
            "pass": sum(1 for r in RESULTADOS if r["veredito"].startswith("PASS")),
            "fail": sum(1 for r in RESULTADOS if r["veredito"] == "FAIL"),
            "outros": sum(1 for r in RESULTADOS
                          if not r["veredito"].startswith("PASS") and r["veredito"] != "FAIL"),
        },
        "tempo_total_s": round(time.time() - t_total, 1),
        "limites": [
            "executado pelo proprio mantenedor; nao e revisao independente",
            "o pacote codec_glifos so existe como .pyc recuperado (fontes perdidos)",
            "nao mede timing side-channel, nao faz steganalise estatistica amplica",
            "AES-GCM/HKDF vem da biblioteca cryptography (nao implementada aqui)",
        ],
    }
    dest = RAIZ / "evidencias" / f"auditoria_codec_{args.data}.json"
    dest.write_text(json.dumps(rel, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nresumo: {rel['resumo']}  tempo={rel['tempo_total_s']}s")
    print(f"relatorio -> {dest.relative_to(RAIZ)}")
    exit_ruim = (
        rel["resumo"]["fail"] > 0
        or rel["resumo"]["outros"] > 0  # REFUTADO/NAO_EXECUTADO tambem contam
        or any(a["severidade"] == "ALTO" for a in ACHADOS)
    )
    return 1 if exit_ruim else 0


def _sha(arr) -> str:
    import hashlib

    return hashlib.sha256(np.ascontiguousarray(arr).tobytes()).hexdigest()[:16]


def _stats(arr) -> dict:
    return {
        "massa": float(np.sum(arr)),
        "media": float(np.mean(arr)),
        "desvio": float(np.std(arr)),
    }


def _pagina_controle(cfg, n_glifos: int) -> np.ndarray | None:
    """Pagina "sem mensagem": ``n_glifos`` glifos nominais (delta = 0) compostos igualmente."""
    try:
        glifos = []
        for _ in range(int(n_glifos)):
            r = bezier.rasterizar_glifo(cfg.glifo, delta=(0.0, 0.0), tamanho=cfg.tamanho_px,
                                        supersampling=cfg.supersampling)
            glifos.append(np.asarray(r.intensidade, dtype=np.float64))
        return codec.compor_pagina(glifos)
    except Exception:  # pragma: no cover
        traceback.print_exc()
        return None


if __name__ == "__main__":
    raise SystemExit(main())
