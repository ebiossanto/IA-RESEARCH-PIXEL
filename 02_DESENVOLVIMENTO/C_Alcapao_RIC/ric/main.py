"""
RIC - Main experiment runner.

Runs all experiments and generates a comprehensive report.
"""

import random
import math
import sys
import os
import time

# Add parent directory to path
sys.path.insert(0, os.path.dirname(__file__))

from graphs import (
    enumerate_graphs,
    incidence_distance,
    compute_d_min,
    compute_distance_matrix,
    graph_stats,
)
from topology import (
    topological_signature,
    betti_numbers,
    topological_distance,
    persistent_homology_simple,
)
from alphabet import (
    greedy_alphabet,
    topological_alphabet,
    alphabet_info,
    compute_d_min,
)
from channel import (
    encode,
    decode,
    simulate_channel,
    bits_per_use,
)
from equivariance import (
    generate_group_elements,
    apply_permutation_to_graph,
    orbit,
    stabilizer,
    orbit_stabilizer_theorem,
    test_invariance,
    compute_orbit_distribution,
    print_group_analysis,
    equivariant_decoding,
)


def experiment_1_enumeration(n):
    """Experiment 1: Enumerate all graphs and compute statistics."""
    print(f"\n{'='*60}")
    print(f"  EXPERIMENT 1: Graph Enumeration (n={n})")
    print(f"{'='*60}")

    graphs = enumerate_graphs(n)
    max_edges = n * (n - 1) // 2

    print(f"\n  Total graphs: {len(graphs)}")
    print(f"  Max edges: {max_edges}")

    # Distribution of edge counts
    edge_counts = {}
    for G in graphs:
        e = len(G)
        edge_counts[e] = edge_counts.get(e, 0) + 1

    print(f"\n  Edge count distribution:")
    for e in sorted(edge_counts.keys()):
        bar = "#" * (edge_counts[e] // 2)
        print(f"    {e:2d} edges: {edge_counts[e]:4d} graphs {bar}")

    # Distribution of topological signatures
    sig_counts = {}
    for G in graphs:
        sig = topological_signature(G, n)
        sig_counts[sig] = sig_counts.get(sig, 0) + 1

    print(f"\n  Topological signature distribution:")
    for sig in sorted(sig_counts.keys()):
        print(f"    (beta_0={sig[0]}, beta_1={sig[1]}): {sig_counts[sig]:4d} graphs")

    return graphs


def experiment_2_distance_matrix(graphs, n, sample_size=20):
    """Experiment 2: Compute and analyze distance matrices."""
    print(f"\n{'='*60}")
    print(f"  EXPERIMENT 2: Incidence Distance Analysis")
    print(f"{'='*60}")

    sample = graphs[:sample_size]
    dist_matrix = compute_distance_matrix(sample)

    # Statistics
    distances = []
    for i in range(len(sample)):
        for j in range(i + 1, len(sample)):
            distances.append(dist_matrix[i][j])

    if distances:
        print(f"\n  Distance statistics (sample of {sample_size} graphs):")
        print(f"    Min: {min(distances)}")
        print(f"    Max: {max(distances)}")
        print(f"    Mean: {sum(distances)/len(distances):.2f}")
        print(f"    Median: {sorted(distances)[len(distances)//2]}")

    # Show distance matrix for first few
    print(f"\n  Distance matrix (first {min(8, len(sample))} graphs):")
    header = "        "
    for j in range(min(8, len(sample))):
        header += f"G{j:02d} "
    print(header)
    for i in range(min(8, len(sample))):
        row = f"    G{i:02d}: "
        for j in range(min(8, len(sample))):
            row += f"  {dist_matrix[i][j]:2d} "
        print(row)

    return dist_matrix


def experiment_3_alphabet_search(graphs, n, q_values=None):
    """Experiment 3: Search for optimal alphabets."""
    print(f"\n{'='*60}")
    print(f"  EXPERIMENT 3: Alphabet Search")
    print(f"{'='*60}")

    if q_values is None:
        q_values = [2, 3, 4, 5, 6]

    results = []
    for q in q_values:
        print(f"\n  --- q={q} ---")

        start = time.time()
        alpha, d_min = greedy_alphabet(graphs, q, n, verbose=True)
        elapsed = time.time() - start

        bpu = bits_per_use(alpha, n)
        t_capability = (d_min - 1) // 2

        print(f"\n  Result: d_min={d_min}, t={t_capability}, "
              f"bits/symbol={bpu:.2f}, time={elapsed:.2f}s")

        alphabet_info(alpha, n)

        results.append({
            "q": q,
            "d_min": d_min,
            "t": t_capability,
            "bits_per_symbol": bpu,
            "alphabet": alpha,
        })

    return results


def experiment_4_channel_simulation(alphabet, n):
    """Experiment 4: Simulate the noisy channel."""
    print(f"\n{'='*60}")
    print(f"  EXPERIMENT 4: Channel Simulation")
    print(f"{'='*60}")

    d_min = compute_d_min(alphabet)
    t = (d_min - 1) // 2

    # Test error levels from 0 to 2*t+2
    error_levels = list(range(0, min(2 * t + 4, 15)))

    results = simulate_channel(
        alphabet, n,
        num_trials=1000,
        error_rates=error_levels,
        verbose=True,
    )

    # Summary
    print(f"\n  Summary:")
    print(f"  Theoretical correction capability: t={t}")
    for r in results:
        status = "OK" if r["success_rate"] > 0.99 else "MARGINAL" if r["success_rate"] > 0.5 else "FAIL"
        print(
            f"    Errors={r['num_errors']}: "
            f"success={r['success_rate']:.3f} [{status}]"
        )

    return results


def experiment_5_topological_separation(alphabet, n):
    """Experiment 5: Analyze topological separation of alphabet."""
    print(f"\n{'='*60}")
    print(f"  EXPERIMENT 5: Topological Separation")
    print(f"{'='*60}")

    for i, K in enumerate(alphabet):
        b0, b1 = topological_signature(K, n)
        print(f"\n  K_{i}: beta_0={b0}, beta_1={b1}, edges={len(K)}")

        D0, D1 = persistent_homology_simple(K, n)
        if D0:
            print(f"    H_0 persistence: {D0}")
        if D1:
            print(f"    H_1 persistence: {D1}")

    # Pairwise topological distances
    print(f"\n  Pairwise topological distances:")
    for i in range(len(alphabet)):
        for j in range(i + 1, len(alphabet)):
            td = topological_distance(alphabet[i], alphabet[j], n, num_trials=3)
            print(f"    d_topo(K_{i}, K_{j}) = {td:.2f}")


def experiment_6_equivariance(alphabet, n):
    """Experiment 6: Test equivariance under group actions."""
    print(f"\n{'='*60}")
    print(f"  EXPERIMENT 6: Equivariance under Group Actions")
    print(f"{'='*60}")

    # Generate groups
    cyclic = generate_group_elements(n, "cyclic")
    dihedral = generate_group_elements(n, "dihedral")

    print_group_analysis(alphabet, cyclic, f"C_{n} (cyclic)", n)
    print_group_analysis(alphabet, dihedral, f"D_{n} (dihedral)", n)

    # Orbit-stabilizer verification
    print(f"\n  === Orbit-Stabilizer Verification ===")
    for i, K in enumerate(alphabet):
        result = orbit_stabilizer_theorem(K, cyclic, n)
        print(
            f"  K_{i}: |Orb|={result['orbit_size']}, "
            f"|Stab|={result['stabilizer_size']}, "
            f"|G|={result['group_size']}, "
            f"holds={result['theorem_holds']}"
        )


def experiment_7_equivariant_decoding(alphabet, n, num_trials=500):
    """Experiment 7: Test equivariant decoding under rotation."""
    print(f"\n{'='*60}")
    print(f"  EXPERIMENT 7: Equivariant Decoding (robustness to rotation)")
    print(f"{'='*60}")

    cyclic = generate_group_elements(n, "cyclic")

    success_standard = 0
    success_equivariant = 0

    for trial in range(num_trials):
        # Random symbol
        sym_idx = random.randint(0, len(alphabet) - 1)
        K = alphabet[sym_idx]

        # Apply random rotation
        perm = random.choice(cyclic)
        K_rotated = apply_permutation_to_graph(K, perm)

        # Standard decoding (ignore rotation)
        decoded_standard = min(
            range(len(alphabet)),
            key=lambda i: incidence_distance(K_rotated, alphabet[i])
        )

        # Equivariant decoding (try all rotations)
        decoded_eq, _, _ = equivariant_decoding(K_rotated, alphabet, cyclic, n)

        if decoded_standard == sym_idx:
            success_standard += 1
        if decoded_eq == sym_idx:
            success_equivariant += 1

    print(f"\n  Standard decoding success: {success_standard/num_trials:.3f}")
    print(f"  Equivariant decoding success: {success_equivariant/num_trials:.3f}")
    print(f"  Improvement: {(success_equivariant - success_standard)/num_trials:.3f}")


def run_full_report(n=4, q=4):
    """Run all experiments and generate a comprehensive report."""
    print(f"\n{'#'*60}")
    print(f"  RIC - Relational Incidence Code")
    print(f"  Full Experiment Report (n={n}, q={q})")
    print(f"{'#'*60}")

    start_time = time.time()

    # Experiment 1
    graphs = experiment_1_enumeration(n)

    # Experiment 2
    experiment_2_distance_matrix(graphs, n, sample_size=min(20, len(graphs)))

    # Experiment 3
    q_values = [min(q, len(graphs))]
    alpha_results = experiment_3_alphabet_search(graphs, n, q_values)
    best_alpha = alpha_results[0]["alphabet"]

    # Experiment 4
    experiment_4_channel_simulation(best_alpha, n)

    # Experiment 5
    experiment_5_topological_separation(best_alpha, n)

    # Experiment 6
    experiment_6_equivariance(best_alpha, n)

    # Experiment 7
    experiment_7_equivariant_decoding(best_alpha, n, num_trials=500)

    elapsed = time.time() - start_time

    print(f"\n{'#'*60}")
    print(f"  Report complete. Total time: {elapsed:.1f}s")
    print(f"{'#'*60}")

    return best_alpha


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="RIC Experiment Runner")
    parser.add_argument("-n", type=int, default=4, help="Number of vertices")
    parser.add_argument("-q", type=int, default=4, help="Alphabet size")
    parser.add_argument("--seed", type=int, default=42, help="Random seed")
    args = parser.parse_args()

    random.seed(args.seed)
    run_full_report(n=args.n, q=args.q)
