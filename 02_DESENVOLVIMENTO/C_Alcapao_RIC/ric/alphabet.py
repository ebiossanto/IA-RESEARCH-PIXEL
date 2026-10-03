"""
RIC - Alphabet search: find optimal codebooks maximizing d_min.

Given all graphs on n vertices, find subsets (alphabets) that
maximize the minimum pairwise incidence distance d_I.
"""

from itertools import combinations
from graphs import enumerate_graphs, incidence_distance, compute_d_min, compute_distance_matrix
from topology import topological_signature, topological_distance


def greedy_alphabet(all_graphs, q, n, verbose=False):
    """
    Greedy search for an alphabet of size q with maximum d_min.

    Algorithm:
      1. Start with the graph having the most edges (highest d_I to empty).
      2. At each step, add the graph that maximizes min distance to existing.

    Returns: (alphabet, d_min)
    """
    if q <= 0:
        return [], float("inf")
    if q > len(all_graphs):
        q = len(all_graphs)

    # Sort by number of edges (descending) as a heuristic
    sorted_graphs = sorted(all_graphs, key=len, reverse=True)

    # Start with the graph that has most edges
    alphabet = [sorted_graphs[0]]

    for step in range(1, q):
        best_graph = None
        best_d_min = -1

        for G in sorted_graphs:
            if G in alphabet:
                continue
            # Compute min distance to existing alphabet
            d_min_candidate = min(
                incidence_distance(G, A) for A in alphabet
            )
            if d_min_candidate > best_d_min:
                best_d_min = d_min_candidate
                best_graph = G

        if best_graph is not None:
            alphabet.append(best_graph)
            if verbose:
                print(
                    f"  Step {step}: added graph with {len(best_graph)} edges, "
                    f"d_min so far = {best_d_min}"
                )
        else:
            break

    d_min = compute_d_min(alphabet)
    return alphabet, d_min


def exhaustive_search(all_graphs, q, n, max_candidates=5000, verbose=False):
    """
    Exhaustive search (for small instances).

    Tries all combinations of q graphs from the candidate pool,
    returning the alphabet with maximum d_min.

    If the pool is too large, pre-filters to max_candidates graphs.
    """
    # Pre-filter: keep graphs with moderate edge count (not too sparse, not too dense)
    max_edges = n * (n - 1) // 2
    min_edges = max(0, max_edges // 4)
    max_edge_count = min(max_edges, 3 * max_edges // 4)

    candidates = [
        G for G in all_graphs
        if min_edges <= len(G) <= max_edge_count
    ]

    if len(candidates) > max_candidates:
        # Sort by edge count and take spread
        candidates.sort(key=len)
        step = max(1, len(candidates) // max_candidates)
        candidates = candidates[::step][:max_candidates]

    if verbose:
        print(f"  Searching over {len(candidates)} candidate graphs")

    best_alphabet = None
    best_d_min = -1
    total_tested = 0

    for combo in combinations(range(len(candidates)), q):
        total_tested += 1
        subset = [candidates[i] for i in combo]
        d_min = compute_d_min(subset)

        if d_min > best_d_min:
            best_d_min = d_min
            best_alphabet = subset
            if verbose and total_tested % 1000 == 0:
                print(f"    Tested {total_tested}, best d_min = {best_d_min}")

    if verbose:
        print(f"  Total combinations tested: {total_tested}")

    return best_alphabet, best_d_min


def topological_alphabet(all_graphs, q, n, verbose=False):
    """
    Search for alphabet optimizing BOTH incidence distance and
    topological separation.

    Uses combined score: d_I + beta_dist + bottleneck_dist
    """
    # Pre-select candidates with diverse topological signatures
    sig_graphs = {}
    for G in all_graphs:
        sig = topological_signature(G, n)
        if sig not in sig_graphs:
            sig_graphs[sig] = []
        sig_graphs[sig].append(G)

    # Pick one representative per signature class (up to q)
    candidates = []
    for sig, graphs in sig_graphs.items():
        # Pick the one with most edges (heuristic)
        best = max(graphs, key=len)
        candidates.append(best)
        if len(candidates) >= q * 3:
            break

    if len(candidates) < q:
        candidates = all_graphs[:min(200, len(all_graphs))]

    # Greedy with combined score
    alphabet = [candidates[0]]

    for step in range(1, q):
        best_graph = None
        best_score = -1

        for G in candidates:
            if G in alphabet:
                continue
            d_min_candidate = min(
                incidence_distance(G, A) for A in alphabet
            )
            # Topological separation
            topo_min = min(
                topological_distance(G, A, n, num_trials=2) for A in alphabet
            )
            score = d_min_candidate + 0.5 * topo_min

            if score > best_score:
                best_score = score
                best_graph = G

        if best_graph is not None:
            alphabet.append(best_graph)
            if verbose:
                d_min_so_far = compute_d_min(alphabet)
                print(
                    f"  Step {step}: d_min={d_min_so_far}, "
                    f"score={best_score:.2f}"
                )

    d_min = compute_d_min(alphabet)
    return alphabet, d_min


def alphabet_info(alphabet, n):
    """Print detailed information about an alphabet."""
    d_min = compute_d_min(alphabet)
    dist_matrix = compute_distance_matrix(alphabet)
    error_capability = (d_min - 1) // 2

    print(f"\n  Alphabet size: {len(alphabet)}")
    print(f"  d_min: {d_min}")
    print(f"  Error correction capability t: {error_capability}")
    print(f"  Bits per symbol: {__import__('math').log2(len(alphabet)) if len(alphabet) > 1 else 0:.2f}")

    print(f"\n  Topological signatures:")
    for i, G in enumerate(alphabet):
        b0, b1 = topological_signature(G, n)
        print(f"    K_{i}: {len(G)} edges, beta_0={b0}, beta_1={b1}")

    print(f"\n  Distance matrix:")
    for i in range(len(alphabet)):
        row = "    "
        for j in range(len(alphabet)):
            row += f"{dist_matrix[i][j]:3d} "
        print(row)

    return d_min, dist_matrix


if __name__ == "__main__":
    from graphs import enumerate_graphs

    print("=== Alphabet Search Demo (n=4, q=4) ===")
    graphs = enumerate_graphs(4)
    print(f"Total graphs: {len(graphs)}")

    print("\n--- Greedy Search ---")
    alpha_greedy, dmin_greedy = greedy_alphabet(graphs, q=4, n=4, verbose=True)
    alphabet_info(alpha_greedy, 4)

    print("\n--- Exhaustive Search ---")
    alpha_exhaust, dmin_exhaust = exhaustive_search(graphs, q=4, n=4, verbose=True)
    alphabet_info(alpha_exhaust, 4)
