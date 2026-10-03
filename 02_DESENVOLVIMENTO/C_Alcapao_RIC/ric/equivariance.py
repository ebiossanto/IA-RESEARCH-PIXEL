"""
RIC - Equivariance under group actions.

Tests whether topological signatures transform predictably
under geometric transformations (rotation, reflection, scaling).

Key concept: Phi(g * X) = rho(g) * Phi(X)
  - If rho is the identity, we have invariance
  - If rho is a known non-trivial action, we have equivariance
"""

import random
from graphs import (
    enumerate_graphs,
    incidence_distance,
    compute_d_min,
    adjacency_matrix,
)
from topology import topological_signature, betti_numbers


def rotate_adjacency(mat, n):
    """
    Rotate adjacency matrix 90 degrees clockwise.
    For a graph on a grid, this permutes vertex labels.

    Simple rotation: vertex i -> (i+1) mod n (cyclic).
    """
    perm = [(i + 1) % n for i in range(n)]
    return permute_vertices(mat, perm, n)


def reflect_adjacency(mat, n):
    """
    Reflect adjacency matrix (reverse vertex order).
    """
    perm = [n - 1 - i for i in range(n)]
    return permute_vertices(mat, perm, n)


def permute_vertices(mat, perm, n):
    """
    Apply vertex permutation to adjacency matrix.
    """
    new_mat = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            new_mat[perm[i]][perm[j]] = mat[i][j]
    return new_mat


def apply_permutation_to_graph(K, perm):
    """
    Apply vertex permutation to a graph (frozenset of edges).
    Only permutes edges where both vertices are in range.
    """
    n = len(perm)
    result = set()
    for e in K:
        i, j = min(e), max(e)
        if i < n and j < n:
            result.add(frozenset({perm[i], perm[j]}))
    return frozenset(result)


def generate_group_elements(n, group_type="cyclic"):
    """
    Generate group elements as permutations of n vertices.

    group_type:
      - "cyclic": C_n (rotation)
      - "dihedral": D_n (rotation + reflection)
      - "full": S_n (all permutations, only for tiny n)
    """
    if group_type == "cyclic":
        return [
            [(i + k) % n for i in range(n)]
            for k in range(n)
        ]
    elif group_type == "dihedral":
        elements = []
        for k in range(n):
            # Rotation
            elements.append([(i + k) % n for i in range(n)])
            # Reflection + rotation
            elements.append([(n - 1 - i + k) % n for i in range(n)])
        return elements
    elif group_type == "full":
        from itertools import permutations
        return [list(p) for p in permutations(range(n))]
    else:
        raise ValueError(f"Unknown group type: {group_type}")


def orbit(K, group_elements):
    """
    Compute the orbit of graph K under the group action.
    """
    orbit_set = set()
    for perm in group_elements:
        K_permuted = apply_permutation_to_graph(K, perm)
        orbit_set.add(K_permuted)
    return frozenset(orbit_set)


def stabilizer(K, group_elements, n):
    """
    Compute the stabilizer of graph K (permutations that fix K).
    """
    stab = []
    for perm in group_elements:
        K_permuted = apply_permutation_to_graph(K, perm)
        if K_permuted == K:
            stab.append(perm)
    return stab


def orbit_stabilizer_theorem(K, group_elements, n):
    """
    Verify |Orb(K)| * |Stab(K)| = |G| (orbit-stabilizer theorem).
    """
    orb = orbit(K, group_elements)
    stab = stabilizer(K, group_elements, n)
    G_size = len(group_elements)

    orb_size = len(orb)
    stab_size = len(stab)

    return {
        "orbit_size": orb_size,
        "stabilizer_size": stab_size,
        "group_size": G_size,
        "theorem_holds": orb_size * stab_size == G_size,
    }


def test_invariance(K, group_elements):
    """
    Test if topological signature is invariant under group action.

    Returns True if Phi(g*K) = Phi(K) for all g in G.
    """
    n = max(max(e) for e in K) + 1 if K else 0
    sig_K = topological_signature(K, n)

    for perm in group_elements:
        K_perm = apply_permutation_to_graph(K, perm)
        sig_perm = topological_signature(K_perm, n)
        if sig_perm != sig_K:
            return False, perm, sig_K, sig_perm

    return True, None, sig_K, sig_K


def test_equivariance(K, group_elements, all_graphs_in_orbit):
    """
    Test equivariance: does the group action permute symbols within the orbit?

    For each g in G and each symbol K_i in the alphabet:
      g * K_i should map to some K_j in the alphabet.
    """
    n = max(max(e) for e in K) + 1 if K else 0
    orbit_set = orbit(K, group_elements)

    # Check if orbit is closed under group action
    for perm in group_elements:
        for K_orb in orbit_set:
            K_perm = apply_permutation_to_graph(K_orb, perm)
            if K_perm not in orbit_set:
                return False

    return True


def compute_orbit_distribution(alphabet, group_elements, n):
    """
    For each symbol in the alphabet, compute its orbit size
    and whether it's invariant under the group.
    """
    results = []
    for i, K in enumerate(alphabet):
        orb = orbit(K, group_elements)
        stab = stabilizer(K, group_elements, n)
        is_invariant = len(orb) == 1

        results.append({
            "symbol": i,
            "orbit_size": len(orb),
            "stabilizer_size": len(stab),
            "is_invariant": is_invariant,
            "num_edges": len(K),
        })

    return results


def equivariant_decoding(received_K, alphabet, group_elements, n):
    """
    Decode using equivariance: find the symbol and group element
    that best matches the received graph.

    Returns (best_symbol_idx, best_group_element, distance).
    """
    best_idx = -1
    best_perm = None
    best_dist = float("inf")

    for perm in group_elements:
        K_perm = apply_permutation_to_graph(received_K, perm)
        for idx, K_ref in enumerate(alphabet):
            d = incidence_distance(K_perm, K_ref)
            if d < best_dist:
                best_dist = d
                best_idx = idx
                best_perm = perm

    return best_idx, best_perm, best_dist


def print_group_analysis(alphabet, group_elements, group_name, n):
    """Print full group analysis for an alphabet."""
    print(f"\n{'='*50}")
    print(f"  Group: {group_name} (|G| = {len(group_elements)})")
    print(f"{'='*50}")

    # Check invariance of topological signatures
    all_invariant = True
    for i, K in enumerate(alphabet):
        invariant, perm, sig_a, sig_b = test_invariance(K, group_elements)
        if not invariant:
            all_invariant = False
            print(f"  K_{i}: NOT invariant! Phi(K)={sig_a}, Phi(g*K)={sig_b}")

    if all_invariant:
        print(f"  All symbols have invariant topological signatures.")

    # Orbit analysis
    orbit_info = compute_orbit_distribution(alphabet, group_elements, n)
    print(f"\n  Orbit analysis:")
    for info in orbit_info:
        print(
            f"    K_{info['symbol']}: "
            f"edges={info['num_edges']}, "
            f"orbit_size={info['orbit_size']}, "
            f"stab_size={info['stabilizer_size']}, "
            f"invariant={'yes' if info['is_invariant'] else 'no'}"
        )

    # Check equivariance closure
    is_equivariant = test_equivariance(alphabet[0], group_elements, alphabet)
    print(f"\n  Orbits closed under group action: {'yes' if is_equivariant else 'no'}")


if __name__ == "__main__":
    from graphs import enumerate_graphs

    print("=== Equivariance Demo (n=4) ===")
    graphs = enumerate_graphs(4)

    # Take a small alphabet
    alpha = graphs[:4]

    # Generate groups
    cyclic_4 = generate_group_elements(4, "cyclic")
    dihedral_4 = generate_group_elements(4, "dihedral")

    print_group_analysis(alpha, cyclic_4, "C_4 (cyclic rotation)", 4)
    print_group_analysis(alpha, dihedral_4, "D_4 (dihedral)", 4)

    # Orbit-stabilizer demo
    print(f"\n=== Orbit-Stabilizer Theorem ===")
    K_test = graphs[5]
    result = orbit_stabilizer_theorem(K_test, cyclic_4, 4)
    print(f"  |Orb|={result['orbit_size']}, "
          f"|Stab|={result['stabilizer_size']}, "
          f"|G|={result['group_size']}, "
          f"theorem holds: {result['theorem_holds']}")
