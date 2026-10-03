#!/usr/bin/env python3
"""
RIC - Suíte de testes do núcleo (grafos, topologia, alfabeto, canal, equivariância).

Sem dependências externas: usa apenas a biblioteca padrão do Python.

Execução:
    python run_tests.py

Sai com código 1 se algum teste falhar (é o que o GitHub Actions verifica).

Os testes são de regressão e de propriedade:
  * valores esperados foram medidos e fixados (ex.: d_min do alfabeto guloso);
  * invariantes matemáticas valem para *todos* os grafos de n vértices
    (fórmula de Euler, teorema de órbita-estabilizador, invariância de Betti).
"""

import math
import random
import sys
import time
import traceback
from itertools import combinations

from graphs import (
    adjacency_matrix,
    compute_d_min,
    compute_distance_matrix,
    edge_vector,
    enumerate_graphs,
    incidence_distance,
    vector_to_graph,
)
from topology import (
    betti_numbers,
    bottleneck_distance,
    persistent_homology_simple,
    topological_distance,
    topological_signature,
)
from alphabet import exhaustive_search, greedy_alphabet
from channel import add_relational_noise, decode, encode, simulate_channel
from equivariance import (
    apply_permutation_to_graph,
    generate_group_elements,
    orbit,
    orbit_stabilizer_theorem,
)
from equivariance import test_equivariance as _fechamento_de_orbita  # nao e coletado como teste

N = 4
ALL_EDGES = [frozenset({i, j}) for i, j in combinations(range(N), 2)]
EMPTY = frozenset()
COMPLETE = frozenset(ALL_EDGES)
GRAPHS = enumerate_graphs(N)


# --------------------------------------------------------------------------
# grafos
# --------------------------------------------------------------------------

def test_contagem_de_grafos():
    assert len(enumerate_graphs(1)) == 1
    assert len(enumerate_graphs(2)) == 2
    assert len(enumerate_graphs(3)) == 8
    assert len(enumerate_graphs(4)) == 64
    assert len(enumerate_graphs(5)) == 1024
    # 2^(n(n-1)/2)
    for n in range(1, 5):
        assert len(enumerate_graphs(n)) == 2 ** (n * (n - 1) // 2)


def test_estrutura_dos_grafos():
    assert len(set(GRAPHS)) == len(GRAPHS), "grafos repetidos na enumeracao"
    for K in GRAPHS:
        for e in K:
            assert isinstance(e, frozenset) and len(e) == 2, f"aresta invalida: {e!r}"
            i, j = sorted(e)
            assert 0 <= i < j < N, f"vertice fora do intervalo: {e!r}"


def test_distancia_de_incidencia_e_metrica():
    assert incidence_distance(EMPTY, EMPTY) == 0
    assert incidence_distance(EMPTY, COMPLETE) == 6
    for a in GRAPHS[:20]:
        for b in GRAPHS[:20]:
            d_ab = incidence_distance(a, b)
            assert d_ab == incidence_distance(b, a), "simetria violada"
            assert d_ab >= 0
            assert (d_ab == 0) == (a == b), "identidade dos indiscerniveis violada"


def test_desigualdade_triangular():
    amostra = GRAPHS[:12]
    for a in amostra:
        for b in amostra:
            for c in amostra:
                assert incidence_distance(a, c) <= (
                    incidence_distance(a, b) + incidence_distance(b, c)
                ), "desigualdade triangular violada"


def test_vetor_e_grafo_sao_inversos():
    for K in GRAPHS:
        assert vector_to_graph(edge_vector(K, ALL_EDGES), ALL_EDGES) == K


def test_matriz_de_adjacencia():
    for K in GRAPHS:
        A = adjacency_matrix(K, N)
        assert A == [list(r) for r in zip(*A)], "matriz nao simetrica"
        assert all(A[i][i] == 0 for i in range(N)), "diagonal nao nula"
        assert all(v in (0, 1) for r in A for v in r), "valor que nao e 0/1"
        assert sum(sum(r) for r in A) // 2 == len(K), "contagem de arestas errada"


def test_d_min_confere_com_a_matriz_de_distancias():
    for q in (2, 4, 8):
        alfabeto, d_min = greedy_alphabet(GRAPHS, q=q, n=N)
        assert len(alfabeto) == q and len(set(alfabeto)) == q
        M = compute_distance_matrix(alfabeto)
        fora_diagonal = [
            M[i][j]
            for i in range(len(alfabeto))
            for j in range(len(alfabeto))
            if i != j
        ]
        assert min(fora_diagonal) == d_min == compute_d_min(alfabeto)


# --------------------------------------------------------------------------
# topologia
# --------------------------------------------------------------------------

def test_numeros_de_betti():
    caminho = {frozenset({0, 1}), frozenset({1, 2}), frozenset({2, 3})}
    dois_componentes = {frozenset({0, 1}), frozenset({2, 3})}
    assert betti_numbers(EMPTY, N) == (4, 0)
    assert betti_numbers(COMPLETE, N) == (1, 3)
    assert betti_numbers(caminho, N) == (1, 0)
    assert betti_numbers(dois_componentes, N) == (2, 0)
    assert topological_signature(COMPLETE, N) == (1, 3)


def test_formula_de_euler_para_todos_os_grafos():
    """beta_1 = |E| - |V| + beta_0 vale para os 64 grafos em 4 vertices."""
    for K in GRAPHS:
        b0, b1 = betti_numbers(K, N)
        assert b1 == len(K) - N + b0, f"Euler violado para {sorted(map(sorted, K))}"
        assert b0 >= 1 and b1 >= 0


def test_diagramas_de_persistencia_conferem_com_os_betti():
    random.seed(0)
    for K in GRAPHS:
        b0, b1 = betti_numbers(K, N)
        D0, D1 = persistent_homology_simple(K, N)
        # cada ciclo independente gera uma barra infinita em H_1
        assert len(D1) == b1, "quantidade de barras H_1 difere de beta_1"
        # H_0 comeca com n componentes e morre (n - beta_0) vezes
        assert len(D0) == N - b0, "quantidade de barras H_0 inesperada"
        for nascimento, morte in D0:
            assert nascimento <= morte, "par (nascimento, morte) invertido"


def test_distancia_de_bottleneck():
    assert bottleneck_distance([], []) == 0.0
    D = [(0.0, 1.0), (0.5, 2.0)]
    assert bottleneck_distance(D, D) == 0.0
    assert bottleneck_distance(D, []) >= 0.0
    assert bottleneck_distance([], D) >= 0.0


def test_distancia_topologica_cobre_a_diferenca_de_betti():
    # beta(empty)=(4,0), beta(completo)=(1,3) -> distancia de Betti = 6
    d = topological_distance(EMPTY, COMPLETE, N)
    assert math.isfinite(d) and d >= 6.0
    assert topological_distance(EMPTY, EMPTY, N) >= 0.0


# --------------------------------------------------------------------------
# alfabeto
# --------------------------------------------------------------------------

def test_alfabeto_guloso():
    alfabeto, d_min = greedy_alphabet(GRAPHS, q=4, n=N)
    assert len(alfabeto) == 4 and len(set(alfabeto)) == 4
    assert d_min == 3, f"d_min inesperado: {d_min}"
    assert (d_min - 1) // 2 == 1, "capacidade de correcao t = floor((d_min-1)/2)"


def test_alfabeto_exaustivo_nao_pior_que_o_guloso():
    _, d_guloso = greedy_alphabet(GRAPHS, q=4, n=N)
    _, d_exato = exhaustive_search(GRAPHS, q=4, n=N)
    assert d_exato == 4
    assert d_exato >= d_guloso, "busca exaustiva pior que a gulosa"


# --------------------------------------------------------------------------
# canal
# --------------------------------------------------------------------------

def test_codificacao_e_decodificacao_sem_ruido():
    random.seed(7)
    alfabeto, _ = greedy_alphabet(GRAPHS, q=4, n=N)
    mensagem = "".join(random.choice("01") for _ in range(40))
    simbolos = encode(mensagem, alfabeto)
    recebidos = [alfabeto[i] for i in simbolos]
    assert decode(recebidos, alfabeto, ALL_EDGES) == simbolos


def test_ruido_relacional_vira_distancia_de_incidencia():
    random.seed(3)
    alfabeto, _ = greedy_alphabet(GRAPHS, q=4, n=N)
    K = alfabeto[0]
    K0, flips = add_relational_noise(K, 0, ALL_EDGES)
    assert K0 == K and flips == 0, "ruido zero deve devolver o mesmo grafo"
    for k in (1, 2, 3):
        Kk, flips = add_relational_noise(K, k, ALL_EDGES)
        assert flips == k
        assert incidence_distance(K, Kk) == k, "flip deve virar distancia de incidencia"


def test_correcao_de_um_erro_e_garantida():
    """d_min = 3 => t = 1: qualquer unico erro de aresta deve ser corrigido."""
    random.seed(123)
    alfabeto, d_min = greedy_alphabet(GRAPHS, q=4, n=N)
    assert (d_min - 1) // 2 >= 1
    for _ in range(200):
        simbolo = random.randrange(len(alfabeto))
        K_ruidoso, _ = add_relational_noise(alfabeto[simbolo], 1, ALL_EDGES)
        assert decode([K_ruidoso], alfabeto, ALL_EDGES)[0] == simbolo


def test_canal_sem_erros_tem_sucesso_total():
    alfabeto, _ = greedy_alphabet(GRAPHS, q=4, n=N)
    resultados = simulate_channel(alfabeto, n=N, num_trials=100, error_rates=[0])
    assert len(resultados) == 1
    r = resultados[0]
    assert set(r) == {"num_errors", "success_rate", "avg_bit_errors", "correctable_rate"}
    assert r["num_errors"] == 0
    assert r["success_rate"] == 1.0
    assert r["avg_bit_errors"] == 0.0


# --------------------------------------------------------------------------
# equivariancia / acao de grupo
# --------------------------------------------------------------------------

def test_tamanhos_dos_grupos():
    assert len(generate_group_elements(4, "cyclic")) == 4
    assert len(generate_group_elements(4, "dihedral")) == 8
    assert len(generate_group_elements(4, "full")) == 24
    assert len(generate_group_elements(5, "cyclic")) == 5


def test_permutacao_identidade_nao_altera_o_grafo():
    identidade = list(range(N))
    for K in GRAPHS:
        assert apply_permutation_to_graph(K, identidade) == K


def test_teorema_de_orbita_estabilizador():
    """|Orb(K)| x |Stab(K)| = |G| para todo grafo e para ambos os grupos."""
    for tipo in ("cyclic", "dihedral"):
        elementos = generate_group_elements(N, tipo)
        for K in GRAPHS:
            r = orbit_stabilizer_theorem(K, elementos, N)
            assert r["theorem_holds"], f"teorema falhou: {tipo}, K={sorted(map(sorted, K))}"
            assert r["orbit_size"] * r["stabilizer_size"] == r["group_size"] == len(elementos)


def test_assinatura_topologica_invariante_sob_permutacao():
    for tipo in ("cyclic", "dihedral"):
        elementos = generate_group_elements(N, tipo)
        for K in GRAPHS:
            assinatura = topological_signature(K, N)
            for p in elementos:
                assert (
                    topological_signature(apply_permutation_to_graph(K, p), N)
                    == assinatura
                ), f"Betti nao invariante: {tipo}"


def test_orbita_e_fechada():
    elementos = generate_group_elements(N, "dihedral")
    for K in GRAPHS:
        orb = orbit(K, elementos)
        assert K in orb
        assert _fechamento_de_orbita(K, elementos, GRAPHS) is True


# --------------------------------------------------------------------------
# integracao
# --------------------------------------------------------------------------

def test_pipeline_fim_a_fim_com_um_erro_por_simbolo():
    """Mensagem -> simbolos -> canal (1 erro cada) -> decodificacao identica."""
    random.seed(2026)
    alfabeto, d_min = greedy_alphabet(GRAPHS, q=4, n=N)
    assert d_min >= 3
    mensagem = "".join(random.choice("01") for _ in range(32))
    simbolos = encode(mensagem, alfabeto)
    corrompidos = []
    for i in simbolos:
        K_ruidoso, _ = add_relational_noise(alfabeto[i], 1, ALL_EDGES)
        corrompidos.append(K_ruidoso)
    assert decode(corrompidos, alfabeto, ALL_EDGES) == simbolos


def test_importacao_dos_modulos_nucleo():
    import importlib

    for nome in ("graphs", "topology", "alphabet", "channel", "equivariance"):
        importlib.import_module(nome)


def test_importacao_dos_modulos_de_imagem():
    """Depende de numpy/Pillow; e ignorado (nao falha) se estiverem ausentes."""
    try:
        import numpy  # noqa: F401
        import PIL  # noqa: F401
    except ImportError:
        print("      (aviso) numpy/Pillow ausentes - modulos de imagem ignorados")
        return
    import importlib

    for nome in (
        "features_v3",
        "image_test",
        "encoding_v3",
        "characterization",
        "invariant_features",
        "symbol_encoding",
        "achievable_encoding",
    ):
        importlib.import_module(nome)


# --------------------------------------------------------------------------
# executor
# --------------------------------------------------------------------------

def _coletar_testes():
    return [
        (nome, fn)
        for nome, fn in sorted(globals().items())
        if nome.startswith("test_")
        and callable(fn)
        and getattr(fn, "__module__", None) == __name__
    ]


def main():
    testes = _coletar_testes()
    print("=" * 64)
    print(f"RIC - suite de testes do nucleo ({len(testes)} testes)")
    print("=" * 64)

    falhas = []
    inicio = time.time()
    for nome, fn in testes:
        try:
            fn()
        except Exception:
            falhas.append((nome, traceback.format_exc()))
            print(f"  [FALHOU] {nome}")
        else:
            print(f"  [ok]     {nome}")
    duracao = time.time() - inicio

    print("-" * 64)
    if falhas:
        for nome, tb in falhas:
            print(f"\n### FALHA em {nome}\n{tb}")
        print(f"{len(falhas)} falha(s), {len(testes) - len(falhas)} ok em {duracao:.2f}s")
        return 1

    print(f"Todos os {len(testes)} testes passaram em {duracao:.2f}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
