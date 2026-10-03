"""
RIC - Topological signatures via simplicial homology.

For small graphs, we compute:
  - beta_0: number of connected components
  - beta_1: number of independent cycles (= |E| - |V| + beta_0)
  - persistence diagram (simplified: we use edge-weight filtration)

The topological signature Phi(K) = (beta_0, beta_1, persistence diagram)
provides the second layer of discrimination beyond incidence distance.
"""

from collections import deque


def connected_components(K, n):
    """
    BFS to find connected components of graph K on n vertices.

    Returns the number of connected components.
    """
    visited = [False] * n
    components = 0

    # Build adjacency list
    adj = [[] for _ in range(n)]
    for edge in K:
        i, j = sorted(edge)
        adj[i].append(j)
        adj[j].append(i)

    for start in range(n):
        if not visited[start]:
            components += 1
            queue = deque([start])
            visited[start] = True
            while queue:
                v = queue.popleft()
                for u in adj[v]:
                    if not visited[u]:
                        visited[u] = True
                        queue.append(u)

    return components


def betti_numbers(K, n):
    """
    Compute Betti numbers beta_0 and beta_1 for a graph K on n vertices.

    beta_0 = number of connected components
    beta_1 = |E| - |V| + beta_0 = number of independent cycles
    """
    beta_0 = connected_components(K, n)
    num_edges = len(K)
    beta_1 = num_edges - n + beta_0
    return beta_0, beta_1


def topological_signature(K, n):
    """
    Compute the topological signature Phi(K) = (beta_0, beta_1).
    """
    beta_0, beta_1 = betti_numbers(K, n)
    return (beta_0, beta_1)


def persistent_homology_simple(K, n, num_filtrations=10):
    """
    Simplified persistent homology using random edge weights.

    For each edge, assign a random weight. Sort edges by weight.
    Track when components merge (H_0) and when cycles form (H_1).

    Returns:
      - D_0: list of (birth, death) pairs for H_0
      - D_1: list of (birth, death) pairs for H_1
    """
    import random

    # Assign random weights to edges
    edges_with_weight = []
    for edge in K:
        w = random.random()
        edges_with_weight.append((w, sorted(edge)))
    edges_with_weight.sort()

    # Union-Find for H_0 tracking
    parent = list(range(n))
    rank = [0] * n

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x, y):
        rx, ry = find(x), find(y)
        if rx == ry:
            return False
        if rank[rx] < rank[ry]:
            rx, ry = ry, rx
        parent[ry] = rx
        if rank[rx] == rank[ry]:
            rank[rx] += 1
        return True

    # Track H_0: components born at 0, die when merged
    component_birth = {i: 0.0 for i in range(n)}
    D_0 = []
    active_components = n

    for weight, edge in edges_with_weight:
        i, j = edge
        if union(i, j):
            # Two components merged - the younger one dies
            ri, rj = find(i), find(j)
            # The component that existed longer survives
            birth_i = component_birth[ri] if ri in component_birth else 0.0
            birth_j = component_birth[rj] if rj in component_birth else 0.0
            if birth_i <= birth_j:
                D_0.append((birth_j, weight))
                component_birth[ri] = min(birth_i, birth_j)
            else:
                D_0.append((birth_i, weight))
                component_birth[rj] = min(birth_i, birth_j)
            active_components -= 1

    # H_1: cycles are born when an edge connects two already-connected vertices
    D_1 = []
    # Re-do union-find to track cycles
    parent2 = list(range(n))
    rank2 = [0] * n

    def find2(x):
        while parent2[x] != x:
            parent2[x] = parent2[parent2[x]]
            x = parent2[x]
        return x

    for weight, edge in edges_with_weight:
        i, j = edge
        if find2(i) == find2(j):
            # This edge creates a cycle
            D_1.append((weight, float("inf")))
        else:
            ri, rj = find2(i), find2(j)
            if rank2[ri] < rank2[rj]:
                ri, rj = rj, ri
            parent2[rj] = ri
            if rank2[ri] == rank2[rj]:
                rank2[ri] += 1

    return D_0, D_1


def bottleneck_distance(D_a, D_b):
    """
    Compute bottleneck distance between two persistence diagrams.

    Uses the naive O(n*m) algorithm suitable for small diagrams.
    Points at infinity are handled by matching to the diagonal.
    """
    if not D_a and not D_b:
        return 0.0

    # Add diagonal points for matching
    all_a = list(D_a)
    all_b = list(D_b)

    max_val = 1.0
    for b, d in all_a + all_b:
        if d < float("inf"):
            max_val = max(max_val, d)

    # Simple bottleneck: match each point in A to nearest in B or diagonal
    if not all_a or not all_b:
        # Match everything to diagonal
        dist = 0.0
        for b, d in all_a:
            if d < float("inf"):
                dist = max(dist, (d - b) / 2)
        for b, d in all_b:
            if d < float("inf"):
                dist = max(dist, (d - b) / 2)
        return dist

    # Greedy matching
    used_b = set()
    max_dist = 0.0

    for b_a, d_a in all_a:
        best_dist = float("inf")
        best_idx = -1
        for idx, (b_b, d_b) in enumerate(all_b):
            if idx in used_b:
                continue
            dist = max(abs(b_a - b_b), abs(d_a - d_b) if d_a < float("inf") and d_b < float("inf") else 0)
            if dist < best_dist:
                best_dist = dist
                best_idx = idx
        if best_idx >= 0:
            used_b.add(best_idx)
            max_dist = max(max_dist, best_dist)
        else:
            # Match to diagonal
            if d_a < float("inf"):
                max_dist = max(max_dist, (d_a - b_a) / 2)

    # Unmatched points in B go to diagonal
    for idx, (b_b, d_b) in enumerate(all_b):
        if idx not in used_b:
            if d_b < float("inf"):
                max_dist = max(max_dist, (d_b - b_b) / 2)

    return max_dist


def topological_distance(K_a, K_b, n, num_trials=5):
    """
    Compute topological distance between two graphs.

    Combines Betti number distance with average bottleneck distance
    over multiple random filtrations.
    """
    sig_a = topological_signature(K_a, n)
    sig_b = topological_signature(K_b, n)

    # Betti distance
    betti_dist = abs(sig_a[0] - sig_b[0]) + abs(sig_a[1] - sig_b[1])

    # Average bottleneck distance over random filtrations
    import random
    random.seed(42)
    bottleneck_sum = 0.0
    for _ in range(num_trials):
        D_a0, D_a1 = persistent_homology_simple(K_a, n)
        D_b0, D_b1 = persistent_homology_simple(K_b, n)
        b0 = bottleneck_distance(D_a0, D_b0)
        b1 = bottleneck_distance(D_a1, D_b1)
        bottleneck_sum += b0 + b1

    avg_bottleneck = bottleneck_sum / num_trials

    return betti_dist + avg_bottleneck


if __name__ == "__main__":
    from graphs import enumerate_graphs

    print("=== Topology Demo (n=4) ===")
    graphs = enumerate_graphs(4)

    for i, G in enumerate(graphs[:6]):
        b0, b1 = betti_numbers(G, 4)
        print(f"  G_{i}: edges={len(G)}, beta_0={b0}, beta_1={b1}")

    print(f"\n=== Persistent Homology (n=4, one graph) ===")
    import random
    random.seed(0)
    G_test = graphs[6]  # some graph with edges
    D0, D1 = persistent_homology_simple(G_test, 4)
    print(f"  Graph: {sorted([sorted(e) for e in G_test])}")
    print(f"  H_0 births/deaths: {D0}")
    print(f"  H_1 births/deaths: {D1}")
