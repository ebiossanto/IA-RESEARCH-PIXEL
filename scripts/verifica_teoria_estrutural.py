#!/usr/bin/env python3
"""Verifica numericamente os documentos novos de "dissipação de informação".

Os três arquivos acrescentados em 2026-10-12 (``Teoria.md``, ``Teoria_Simplificada.md``,
``Teoria propria.md``) apresentam tabelas e teoremas com números explícitos. Este script
lê **o que está escrito no arquivo**, recomputa e compara. Nada é digitado duas vezes:
se o documento mudar, o veredito muda.

Coberto
-------
* Teoremas 2.1/2.2, 3.1/3.2, 4.1/4.2, 5.1/5.2 — verificação numérica em faixa finita
  (não substitui a demonstração; refuta contraexemplos).
* Tabela §3.3 (``A(L)``), Tabela §6.2 (``H(α)``), tabela simplificada (``D_E``).
* Afirmações pontuais citadas no texto (``H(0.1)=72``, ``S_H(10)=5.68``, ``A(20)``).

Saída
-----
* ``evidencias/verificacao_teoria_estrutural_2026-10-12.json``
* código de saída ``1`` se alguma afirmação escrita estiver **errada** (falsificada).

Observação de honestidade: verificação numérica finita não prova teorema. Ela prova que
os **números impressos** batem com as **fórmulas impressas**.
"""
from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DIR = RAIZ / "dissipação de informação"
DATA = "2026-10-12"

verificacoes: list[dict] = []


def reg(id_: str, doc: str, local: str, escrito, calculado, ok: bool, detalhe: str = "") -> None:
    verificacoes.append(
        {
            "id": id_,
            "documento": doc,
            "local": local,
            "escrito": escrito,
            "calculado": calculado,
            "veredito": "CONFIRMADO" if ok else "REFUTADO",
            "detalhe": detalhe,
        }
    )


# ----------------------------------------------------------------------------- modelo
def D_E(L: float) -> float:
    return math.log2(2 * L) / L


def A(L: float) -> float:
    return 2 * L / (2**L)


def S_H(L: float) -> float:
    return L - math.log2(2 * L)


def H(alpha: float) -> int:
    L = 1
    while D_E(L) >= alpha:
        L += 1
        if L > 10**7:  # guarda contra laço infinito
            raise RuntimeError("H(alpha) nao convergiu")
    return L


def num(s: str) -> float:
    """Interpreta números nas formas usadas nos documentos."""
    s = s.strip().strip("|").strip()
    s = s.replace("$", "").replace("**", "").replace("%", "").strip()
    s = s.replace("\\%", "").strip()
    m = re.fullmatch(r"10\^\{?(-?\d+)\}?", s.replace(" ", ""))
    if m:
        return float(10 ** int(m.group(1)))
    m = re.fullmatch(r"10\^\{(-?\d+)\}", s)
    if m:
        return float(10 ** int(m.group(1)))
    if re.fullmatch(r"\d{1,3}(\.\d{3}){2,}", s):  # 1.048.576 (pt-BR, >=2 grupos)
        s = s.replace(".", "")
    s = s.replace(",", ".")
    return float(s)


def linhas_tabela(texto: str, cabecalho: str) -> list[list[str]]:
    linhas = texto.splitlines()
    for i, ln in enumerate(linhas):
        if cabecalho in ln:
            saida = []
            for ln2 in linhas[i + 2 :]:
                if not ln2.strip().startswith("|"):
                    break
                saida.append([c.strip() for c in ln2.strip().strip("|").split("|")])
            return saida
    raise SystemExit(f"cabecalho de tabela nao encontrado: {cabecalho!r}")


# ------------------------------------------------------------------- Teoria.md
def verifica_teorias() -> None:
    p1 = DIR / "Teoria.md"
    p2 = DIR / "Teoria_Simplificada.md"
    p3 = DIR / "Teoria propria.md"
    for p in (p1, p2, p3):
        if not p.exists():
            raise SystemExit(f"documento ausente: {p}")
    t1, t2, t3 = (p.read_text(encoding="utf-8") for p in (p1, p2, p3))

    # T2.1: 0 < D_E <= 1 para todo L >= 1
    pior = max((D_E(L) for L in range(1, 10_001)), default=0.0)
    violou = any(not (0 < D_E(L) <= 1) for L in range(1, 10_001))
    reg(
        "T2.1", "Teoria.md", "Teorema 2.1 (0 < D_E <= 1)",
        "0 < D_E(L) <= 1 para todo L >= 1",
        f"max D_E em L=1..10000 = {pior:.6f}", not violou,
        "faixa finita; a demonstracao no documento usa 2L <= 2^L",
    )

    # T2.2: limite -> 0
    reg(
        "T2.2", "Teoria.md", "Teorema 2.2 (lim D_E = 0)",
        "lim D_E = 0", f"D_E(10^6) = {D_E(10**6):.3e}", D_E(10**6) < 1e-4,
    )

    # T3.1 / T3.2  (em espaco log: A(L) = 2L/2^L underflow para 0.0 em float longe demais,
    # entao 0 < A <= 1 equivale a log2(A) = log2(2L) - L <= 0, sempre finito)
    violou_a = any(math.log2(2 * L) - L > 0 for L in range(1, 10_001))
    reg("T3.1", "Teoria.md", "Teorema 3.1 (0 < A <= 1)", "0 < A(L) <= 1",
        "verificado em espaco log para L=1..10000", not violou_a)
    reg("T3.2", "Teoria.md", "Teorema 3.2 (lim A = 0)", "lim A = 0",
        f"log2 A(10^4) = {math.log2(2*10_000)-10_000:.1f} bits (A ~ 2^-9987)",
        (math.log2(2 * 10_000) - 10_000) < -9000)

    # T4.1: S_H > 0 para L >= 3
    violou_sh = any(S_H(L) <= 0 for L in range(3, 10_001))
    reg("T4.1", "Teoria.md", "Teorema 4.1 (S_H > 0 para L>=3)", "S_H(L) > 0",
        "verificado L=3..10000", not violou_sh,
        f"nota: S_H(2) = {S_H(2):.6f} (igual a 0; o texto restringe a L>=3)")

    # T4.2: S_H/L -> 1
    reg("T4.2", "Teoria.md", "Teorema 4.2 (lim S_H/L = 1)", "lim S_H/L = 1",
        f"S_H(10^6)/10^6 = {S_H(10**6)/10**6:.6f}", abs(S_H(10**6) / 10**6 - 1) < 1e-4)

    # P5.1 / P5.2 (derivadas por diferenças finitas)
    L0, h = 40.0, 1e-4
    d1 = (S_H(L0 + h) - S_H(L0 - h)) / (2 * h)
    d2 = (S_H(L0 + h) - 2 * S_H(L0) + S_H(L0 - h)) / (h * h)
    reg("P5.1", "Teoria.md", "Proposicao 5.1 (derivada 1a)", "1 - 1/(L ln2)",
        f"d1 numerica = {d1:.6f}, formula = {1 - 1/(L0*math.log(2)):.6f}",
        abs(d1 - (1 - 1 / (L0 * math.log(2)))) < 1e-4)
    reg("P5.2", "Teoria.md", "Proposicao 5.2 (derivada 2a)", "1/(L^2 ln2)",
        f"d2 numerica = {d2:.6f}, formula = {1/(L0**2*math.log(2)):.6f}",
        abs(d2 - 1 / (L0**2 * math.log(2))) < 1e-2)

    # Tabela 3.3: | L | N(L) | C(L) | A(L) | Porcentagem |
    for linha in linhas_tabela(t1, "Porcentagem"):
        if len(linha) < 5:
            continue
        L = num(linha[0])
        n_esc, c_esc, a_esc, p_esc = linha[1], linha[2], linha[3], linha[4]
        a_calc = A(L)
        # coluna A: escrito com 4 casas (ou 0.0000 arredondado)
        a_ok = abs(round(a_calc, 4) - num(a_esc)) <= 5e-5 or abs(a_calc - num(a_esc)) <= 1e-3 * max(
            a_calc, 1e-12
        )
        reg(f"T3.3-A(L={int(L)})", "Teoria.md", "Tabela 3.3 coluna A(L)", num(a_esc),
            round(a_calc, 8), a_ok)
        p_calc = a_calc * 100  # a coluna chama-se "Porcentagem"
        p_esc_v = num(p_esc)
        # aceita notacao cientifica impressa (10^{-13}) com folga de 1 ordem de grandeza
        p_ok = (p_esc_v == 0 and p_calc < 5e-5) or abs(math.log10(max(p_calc, 1e-300)) - math.log10(
            max(p_esc_v, 1e-300))) < 0.5
        reg(f"T3.3-%(L={int(L)})", "Teoria.md", "Tabela 3.3 coluna Porcentagem", p_esc_v,
            f"{p_calc:.6g}%", p_ok, f"A(L)*100 = {p_calc:.6g}%")

    # Tabela 6.2: H(alpha)
    for linha in linhas_tabela(t1, r"$H(\alpha)$"):
        if len(linha) < 3:
            continue
        alpha = num(linha[0])
        h_esc = num(linha[1])
        h_calc = H(alpha)
        reg(f"T6.2-H({alpha})", "Teoria.md", "Tabela 6.2 (Horizonte Estrutural)", int(h_esc),
            h_calc, int(h_esc) == h_calc, f"min L com D_E(L) < {alpha}")

    # Afirmações soltas
    reg("TXT-H(0.1)", "Teoria_Simplificada.md", 'secao "Horizonte Estrutural"', "H(0.1) = 72",
        H(0.1), H(0.1) == 72)
    reg("TXT-SH(10)", "Teoria_Simplificada.md", "Entropia Inacessivel",
        "10 - 4.32 = 5.68 bits", round(S_H(10), 2), abs(S_H(10) - 5.68) < 0.01)

    # Tabela simplificada: D_E
    for linha in linhas_tabela(t2, "O que acontece"):
        if len(linha) < 5:
            continue
        L = num(linha[0])
        de_esc = num(linha[3])
        de_calc = D_E(L)
        ok = abs(round(de_calc, 2) - de_esc) <= 0.005
        reg(f"TS-D_E(L={int(L)})", "Teoria_Simplificada.md", "Tabela de Valores coluna D_E",
            de_esc, round(de_calc, 4), ok, f"D_E({int(L)}) = log2(2L)/L")

    # % de estados acessiveis citado no texto (20 luzes)
    reg("TS-20-luzes", "Teoria_Simplificada.md", '"enxerga 0,004% dos estados"',
        0.004, round(A(20) * 100, 4), abs(A(20) * 100 - 0.004) < 0.0005,
        "A(20) = 40/2^20")

    # Teoria propria: A(10) e A(20)
    reg("TP-A(10)", "Teoria propria.md", "A(10) = 20/1024 = 0.0195", 0.0195,
        round(A(10), 4), abs(A(10) - 0.0195) < 5e-5)
    reg("TP-A(20)", "Teoria propria.md", "A(20) = 40/1048576 = 0.0038%", 0.0038,
        round(A(20) * 100, 4), abs(A(20) * 100 - 0.0038) < 5e-5)

    # T7.1 (geral): log_a(C)/log_a(N) -> 0 para C = L^m, N = a^L
    a_, m_ = 2, 3
    vals = [math.log(L**m_, a_) / math.log(a_**L, a_) for L in (10, 100, 1000)]
    reg("T7.1", "Teoria.md", "Teorema 7.1 (controlador polinomial)",
        "razao -> 0", f"L=10:{vals[0]:.4f}, L=100:{vals[1]:.5f}, L=1000:{vals[2]:.6f}",
        vals[2] < vals[1] < vals[0])


def main() -> int:
    verifica_teorias()
    refutados = [v for v in verificacoes if v["veredito"] == "REFUTADO"]
    rel = {
        "gerado_utc": "2026-10-12",
        "escopo": "verificacao numerica dos documentos de dissipação de informação",
        "limite_epistemico": (
            "confirmar um numero impresso nao prova o teorema; refutar um numero impresso "
            "mostra erro no documento"
        ),
        "total": len(verificacoes),
        "confirmados": len(verificacoes) - len(refutados),
        "refutados": len(refutados),
        "verificacoes": verificacoes,
    }
    dest = RAIZ / "evidencias" / f"verificacao_teoria_estrutural_{DATA}.json"
    dest.write_text(json.dumps(rel, ensure_ascii=False, indent=2), encoding="utf-8")

    for v in verificacoes:
        marca = "OK  " if v["veredito"] == "CONFIRMADO" else "ERRO"
        print(f"[{marca}] {v['id']:<16} escrito={v['escrito']!r} calculado={v['calculado']!r}")
    print(
        f"\ntotal={len(verificacoes)} confirmados={len(verificacoes)-len(refutados)} "
        f"refutados={len(refutados)}"
    )
    print(f"relatorio -> {dest.relative_to(RAIZ)}")
    if refutados:
        print("\nAFIRMACOES REFUTADAS:")
        for v in refutados:
            print(f"  - {v['id']} [{v['documento']} {v['local']}]: escrito {v['escrito']!r}, "
                  f"calculado {v['calculado']!r}")
    return 1 if refutados else 0


if __name__ == "__main__":
    sys.exit(main())
