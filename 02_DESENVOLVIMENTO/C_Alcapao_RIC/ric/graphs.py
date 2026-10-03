"""
RIC - Graph enumeration, edge representation, and incidence distance.

A graph K on n vertices is represented as a frozenset of edges,
where each edge is a frozenset of two vertex indices {i, j}.

The incidence distance d_I(K_a, K_b) = |E_a △ E_b| counts the number
of edges that differ between two graphs.
"""

from itertools import combinations


def enumerate_graphs(n):
    """
    Enumerate all simple graphs on n labeled vertices {0, 1, ..., n-1}.

    Returns a list of frozensets, each frozenset being a set of edges.
    Each edge is a frozenset {i, j} with i < j.
    """
    vertices = list(range(n))
    all_edges = [frozenset({i, j}) for i, j in combinations(vertices, 2)]
    m = len(all_edges)

    graphs = []
    for mask in range(2 ** m):
        edges = frozenset(
            all_edges[k] for k in range(m) if mask & (1 << k)
        )
        graphs.append(edges)
    return graphs


def incidence_distance(K_a, K_b):
    """
    Incidence distance: d_I(K_a, K_b) = |E_a △ E_b|.

    This is the size of the symmetric difference of edge sets.
    """
    return len(K_a.symmetric_difference(K_b))


def edge_vector(K, all_edges):
    """
    Convert a graph (frozenset of edges) to a binary vector
    of length len(all_edges).
    """
    return tuple(1 if e in K else 0 for e in all_edges)


def vector_to_graph(v, all_edges):
    """
    Convert a binary vector back to a frozenset of edges.
    """
    return frozenset(all_edges[k] for k in range(len(v)) if v[k] == 1)


def adjacency_matrix(K, n):
    """
    Return adjacency matrix as a list of lists for graph K on n vertices.
    """
    mat = [[0] * n for _ in range(n)]
    for edge in K:
        i, j = sorted(edge)
        mat[i][j] = 1
        mat[j][i] = 1
    return mat


def graph_stats(K, n):
    """
    Return basic statistics of a graph.
    """
    num_edges = len(K)
    max_edges = n * (n - 1) // 2
    return {
        "vertices": n,
        "edges": num_edges,
        "max_edges": max_edges,
        "density": num_edges / max_edges if max_edges > 0 else 0,
    }


def compute_d_min(alphabet):
    """
    Given an alphabet (list of frozensets of edges),
    compute the minimum pairwise incidence distance.
    """
    if len(alphabet) < 2:
        return float("inf")
    d_min = float("inf")
    for i in range(len(alphabet)):
        for j in range(i + 1, len(alphabet)):
            d = incidence_distance(alphabet[i], alphabet[j])
            if d < d_min:
                d_min = d
    return d_min


def compute_distance_matrix(alphabet):
    """
    Compute the full pairwise distance matrix for an alphabet.
    """
    n = len(alphabet)
    mat = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            d = incidence_distance(alphabet[i], alphabet[j])
            mat[i][j] = d
            mat[j][i] = d
    return mat


if __name__ == "__main__":
    print("=== Graph Enumeration Demo (n=4) ===")
    graphs = enumerate_graphs(4)
    print(f"Total graphs on 4 vertices: {len(graphs)}")

    # Show some examples
    for i, G in enumerate(graphs[:8]):
        print(f"  G_{i}: {len(G)} edges, edges={sorted([sorted(e) for e in G])}")

    print(f"\n=== Incidence Distance ===")
    G1 = graphs[0]  # empty graph
    G2 = graphs[-1]  # complete graph
    print(f"  d_I(empty, complete) = {incidence_distance(G1, G2)}")
    print(f"  Expected: {4 * 3 // 2} = {len(list(combinations(range(4), 2)))}")
