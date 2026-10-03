"""
RIC - Abordagem B: Decodificação Equivariante.

Usa features v3 (boa discriminação) + decodificação equivariante:
- Testa 4 rotações (0°, 90°, 180°, 270°) da imagem
- Extrai grafo de cada rotação
- Decodifica cada uma
- Voto majoritário

Ideia: se imagem foi rotacionada por θ, então rotacionar por (k*90° - θ)
para algum k ∈ {0,1,2,3} "desfaz" a rotação.
"""

import sys, os, time
import numpy as np
from collections import Counter

sys.path.insert(0, os.path.dirname(__file__))

from features_v3 import build_graph_v3, compute_patch_features_v3
from image_test import rotate_image, add_noise, scale_image
from graphs import incidence_distance

GR, GC = 2, 3
N = GR * GC
SYM_SIZE = 48
THRESHOLD = 0.75


def make_symbol(kind, size=48):
    """8 visually distinct symbols (v2 design - original)."""
    img = np.ones((size, size), dtype=np.uint8) * 255
    c = size // 2
    m = size // 8
    if kind == 0:
        img[m:c, m:size - m] = 0
    elif kind == 1:
        img[c:size - m, m:size - m] = 0
    elif kind == 2:
        img[m:size - m, m:c] = 0
    elif kind == 3:
        img[m:size - m, c:size - m] = 0
    elif kind == 4:
        img[m:c, m:c] = 0
        img[c:size - m, c:size - m] = 0
    elif kind == 5:
        img[m:c, c:size - m] = 0
        img[c:size - m, m:c] = 0
    elif kind == 6:
        img[c - 1:c + 2, m:size - m] = 0
        img[m:size - m, c - 1:c + 2] = 0
    elif kind == 7:
        img[m:m + 2, m:size - m] = 0
        img[size - m - 2:size - m, m:size - m] = 0
        img[m:size - m, m:m + 2] = 0
        img[m:size - m, size - m - 2:size - m] = 0
    return img


def assignment_to_image(assignment, gr=GR, gc=GC, size=SYM_SIZE):
    doc = np.ones((gr * size, gc * size), dtype=np.uint8) * 255
    for idx, kind in enumerate(assignment):
        r, c = idx // gc, idx % gc
        s = make_symbol(kind, size)
        y0, x0 = r * size, c * size
        doc[y0:y0 + size, x0:x0 + size] = s
    return doc


def assignment_to_graph(assignment, threshold=THRESHOLD):
    doc = assignment_to_image(assignment)
    K_list, _, _ = build_graph_v3(doc, GR, GC, threshold=threshold)
    return frozenset(frozenset(e) for e in K_list)


def build_alphabet(num_samples=3000, threshold=THRESHOLD):
    graph_to_assignments = {}
    for i in range(num_samples):
        assign = np.random.randint(0, 8, N)
        K = assignment_to_graph(assign, threshold)
        key = frozenset(K)
        if key not in graph_to_assignments:
            graph_to_assignments[key] = []
        graph_to_assignments[key].append(assign.copy())
        if (i + 1) % 1000 == 0:
            print(f"    {i+1}/{num_samples}: {len(graph_to_assignments)} graphs")
    return graph_to_assignments


def select_alphabet(graph_map, q=4, min_assignments=10):
    robust = [(K, assigns) for K, assigns in graph_map.items()
              if len(assigns) >= min_assignments]
    if len(robust) < q:
        robust = sorted(graph_map.items(), key=lambda x: -len(x[1]))[:q]
    robust.sort(key=lambda x: -len(x[1]))

    selected = [robust[0]]
    remaining = robust[1:]
    for _ in range(q - 1):
        best_pos = -1
        best_dmin = -1
        for pos, (K, _) in enumerate(remaining):
            dmin = min(incidence_distance(K, s[0]) for s in selected)
            if dmin > best_dmin:
                best_dmin = dmin
                best_pos = pos
        if best_pos >= 0:
            selected.append(remaining[best_pos])
            remaining.pop(best_pos)

    alphabet = [K for K, _ in selected]
    assignments_map = {K: assigns for K, assigns in selected}

    d_min = float("inf")
    for i in range(len(alphabet)):
        for j in range(i + 1, len(alphabet)):
            d_min = min(d_min, incidence_distance(alphabet[i], alphabet[j]))
    if len(alphabet) < 2:
        d_min = 0

    return alphabet, assignments_map, d_min


def encode_message(bits, alphabet, assignments_map):
    q = len(alphabet)
    bps = int(np.log2(q)) if q > 1 else 1
    symbols = []
    for i in range(0, len(bits), bps):
        chunk = bits[i:i + bps]
        while len(chunk) < bps:
            chunk += "0"
        symbols.append(int(chunk, 2) % q)

    use_counter = {}
    assignments = []
    for sym_idx in symbols:
        K = alphabet[sym_idx]
        avail = assignments_map.get(K, [])
        if avail:
            c = use_counter.get(sym_idx, 0)
            assignments.append(avail[c % len(avail)])
            use_counter[sym_idx] = c + 1
        else:
            assignments.append(np.random.randint(0, 8, N))
    return assignments, symbols


def decode_standard(image, alphabet, threshold=THRESHOLD):
    """Standard decoding (no rotation handling)."""
    K_list, _, _ = build_graph_v3(image, GR, GC, threshold=threshold)
    K_obs = frozenset(frozenset(e) for e in K_list)

    best_idx = -1
    best_dist = float("inf")
    for i, K in enumerate(alphabet):
        d = incidence_distance(K_obs, K)
        if d < best_dist:
            best_dist = d
            best_idx = i
    return best_idx, best_dist


def decode_equivariant(image, alphabet, threshold=THRESHOLD, num_rotations=4):
    """
    Equivariant decoding:
    1. Rotate image by k*90° for k=0,1,2,3
    2. Extract graph from each
    3. Decode each
    4. Majority vote

    Returns: (decoded_idx, votes, distances)
    """
    votes = []
    all_distances = []

    for k in range(num_rotations):
        if k == 0:
            img_k = image
        else:
            img_k = rotate_image(image, k * 90)

        K_list, _, _ = build_graph_v3(img_k, GR, GC, threshold=threshold)
        K_obs = frozenset(frozenset(e) for e in K_list)

        best_idx = -1
        best_dist = float("inf")
        dists = []
        for i, K in enumerate(alphabet):
            d = incidence_distance(K_obs, K)
            dists.append(d)
            if d < best_dist:
                best_dist = d
                best_idx = i

        votes.append(best_idx)
        all_distances.append(dists)

    # Majority vote
    vote_counts = Counter(votes)
    decoded_idx = vote_counts.most_common(1)[0][0]

    return decoded_idx, votes, all_distances


def test_equivariant(num_trials=100, q=4):
    """
    Compare standard vs equivariant decoding.
    """
    print("=" * 60)
    print("  Abordagem B: Decodificação Equivariante")
    print("=" * 60)

    # Build alphabet
    print("\n[1] Building alphabet...")
    graph_map = build_alphabet(num_samples=3000, threshold=THRESHOLD)
    alphabet, assignments_map, d_min = select_alphabet(graph_map, q=q)
    bps = int(np.log2(len(alphabet))) if len(alphabet) > 1 else 1
    print(f"  q={len(alphabet)}, d_min={d_min}, bps={bps}")

    transforms = [
        ("identity", lambda img: img),
        ("rot_15", lambda img: rotate_image(img, 15)),
        ("rot_30", lambda img: rotate_image(img, 30)),
        ("rot_45", lambda img: rotate_image(img, 45)),
        ("rot_90", lambda img: rotate_image(img, 90)),
        ("rot_135", lambda img: rotate_image(img, 135)),
        ("rot_180", lambda img: rotate_image(img, 180)),
        ("rot_270", lambda img: rotate_image(img, 270)),
        ("noise_10", lambda img: add_noise(img, 10)),
        ("noise_20", lambda img: add_noise(img, 20)),
        ("scale_0.9", lambda img: scale_image(img, 0.9)),
        ("scale_1.1", lambda img: scale_image(img, 1.1)),
    ]

    results_std = {name: [] for name, _ in transforms}
    results_eq = {name: [] for name, _ in transforms}

    print(f"\n[2] Testing ({num_trials} trials)...")
    for trial in range(num_trials):
        msg_len = bps * 3
        message = "".join(str(np.random.randint(0, 2)) for _ in range(msg_len))
        assignments, symbols = encode_message(message, alphabet, assignments_map)

        for sym_idx, assign in zip(symbols, assignments):
            img = assignment_to_image(assign)
            for tf_name, tf_func in transforms:
                img_t = tf_func(img)

                # Standard
                decoded_std, _ = decode_standard(img_t, alphabet)
                results_std[tf_name].append(decoded_std == sym_idx)

                # Equivariant
                decoded_eq, _, _ = decode_equivariant(img_t, alphabet)
                results_eq[tf_name].append(decoded_eq == sym_idx)

    # Results
    print(f"\n[3] Results:")
    print(f"  {'Transform':12s} {'Standard':>10s} {'Equivariant':>12s} {'Melhora':>10s}")
    print(f"  {'-'*46}")
    for name in results_std:
        std_rate = sum(results_std[name]) / max(len(results_std[name]), 1)
        eq_rate = sum(results_eq[name]) / max(len(results_eq[name]), 1)
        delta = eq_rate - std_rate
        marker = "OK" if eq_rate > 0.9 else ("~" if eq_rate > 0.5 else "X")
        print(f"  {name:12s} {std_rate:9.3f} {eq_rate:11.3f} {delta:+9.3f} {marker}")

    # Summary
    avg_std = np.mean([sum(v)/len(v) for v in results_std.values()])
    avg_eq = np.mean([sum(v)/len(v) for v in results_eq.values()])
    print(f"\n  Média geral: std={avg_std:.3f}, equiv={avg_eq:.3f}")

    # Only rotations
    rot_names = [n for n, _ in transforms if n.startswith("rot")]
    avg_std_rot = np.mean([sum(results_std[n])/len(results_std[n]) for n in rot_names])
    avg_eq_rot = np.mean([sum(results_eq[n])/len(results_eq[n]) for n in rot_names])
    print(f"  Média rotações: std={avg_std_rot:.3f}, equiv={avg_eq_rot:.3f}")

    return results_std, results_eq, alphabet, d_min


if __name__ == "__main__":
    t0 = time.time()
    results_std, results_eq, alpha, dmin = test_equivariant(num_trials=100, q=4)
    print(f"\n  Total time: {time.time()-t0:.1f}s")
