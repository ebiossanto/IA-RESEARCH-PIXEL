"""
RIC - Encoding with achievable alphabet.

Key insight: build the alphabet FROM real image graphs,
not from abstract graph enumeration. Then encode by finding
the symbol arrangement that produces the target graph.
"""

import sys, os, time
import numpy as np
from collections import Counter

sys.path.insert(0, os.path.dirname(__file__))

from image_test import build_ric_from_image, rotate_image, add_noise, scale_image
from graphs import incidence_distance, enumerate_graphs

GR, GC = 2, 3
N = GR * GC
SYM_SIZE = 48
THRESHOLD = 0.90


def make_symbol(kind, size=48):
    """Create 8 visually distinct symbols (v2 design)."""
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
    """Build an image from a symbol assignment vector."""
    doc = np.ones((gr * size, gc * size), dtype=np.uint8) * 255
    for idx, kind in enumerate(assignment):
        r, c = idx // gc, idx % gc
        s = make_symbol(kind, size)
        y0, x0 = r * size, c * size
        doc[y0:y0 + size, x0:x0 + size] = s
    return doc


def assignment_to_graph(assignment, threshold=THRESHOLD):
    """Build the relational graph for a symbol assignment."""
    doc = assignment_to_image(assignment)
    K, _, R = build_ric_from_image(doc, GR, GC, threshold=threshold)
    return K


def build_achievable_alphabet(num_samples=2000, threshold=THRESHOLD, verbose=True):
    """
    Enumerate symbol assignments, extract graphs, keep distinct ones.
    Returns list of (graph, assignment) pairs.
    """
    if verbose:
        print(f"  Sampling {num_samples} random assignments...")

    graph_to_assignments = {}
    for i in range(num_samples):
        assign = np.random.randint(0, 8, N)
        K = assignment_to_graph(assign, threshold)
        key = frozenset(K)
        if key not in graph_to_assignments:
            graph_to_assignments[key] = []
        graph_to_assignments[key].append(assign.copy())

        if verbose and (i + 1) % 500 == 0:
            print(f"    {i+1}/{num_samples}: {len(graph_to_assignments)} unique graphs")

    # Sort by frequency (most common = easiest to encode)
    sorted_graphs = sorted(graph_to_assignments.items(),
                           key=lambda x: -len(x[1]))

    alphabet = []
    assignments_map = {}
    for K, assigns in sorted_graphs:
        alphabet.append(K)
        assignments_map[frozenset(K)] = assigns

    if verbose:
        print(f"  Found {len(alphabet)} unique achievable graphs")
        edge_counts = [len(K) for K in alphabet]
        print(f"  Edge counts: {sorted(edge_counts)}")

    return alphabet, assignments_map


def select_best_alphabet(alphabet, assignments_map, q=4, min_assignments=20):
    """
    Select q graphs from achievable alphabet that maximize d_min.
    Only considers graphs with >= min_assignments (robustness filter).
    """
    # Filter to robust graphs only
    robust = []
    for K in alphabet:
        key = frozenset(K)
        n = len(assignments_map.get(key, []))
        if n >= min_assignments:
            robust.append(K)

    if len(robust) < q:
        # Fallback: lower threshold
        min_assignments = max(5, min_assignments // 4)
        robust = []
        for K in alphabet:
            key = frozenset(K)
            n = len(assignments_map.get(key, []))
            if n >= min_assignments:
                robust.append(K)

    if len(robust) < q:
        robust = alphabet[:q]

    # Greedy: start with most frequent, add graph maximizing d_min
    scored = []
    for K in robust:
        key = frozenset(K)
        n = len(assignments_map.get(key, []))
        scored.append((K, n))
    scored.sort(key=lambda x: -x[1])

    selected = [scored[0][0]]
    remaining = [K for K, n in scored[1:]]

    for _ in range(q - 1):
        best_K = None
        best_dmin = -1
        for K in remaining:
            dmin = min(incidence_distance(K, s) for s in selected)
            if dmin > best_dmin:
                best_dmin = dmin
                best_K = K
        if best_K is not None:
            selected.append(best_K)
            remaining.remove(best_K)

    selected_assignments = {}
    for K in selected:
        key = frozenset(K)
        selected_assignments[key] = assignments_map.get(key, [])

    # Compute d_min
    d_min = float("inf")
    for i in range(len(selected)):
        for j in range(i + 1, len(selected)):
            d = incidence_distance(selected[i], selected[j])
            d_min = min(d_min, d)
    if len(selected) < 2:
        d_min = 0

    return selected, selected_assignments, d_min


def encode_message(message_bits, alphabet, assignments_map):
    """
    Encode binary message as sequence of alphabet symbols.

    Returns list of assignments (one per symbol) and symbol indices.
    Uses different assignments for repeated symbols (diversification).
    """
    q = len(alphabet)
    bps = int(np.log2(q)) if q > 1 else 1

    symbols = []
    for i in range(0, len(message_bits), bps):
        chunk = message_bits[i:i + bps]
        while len(chunk) < bps:
            chunk += "0"
        idx = int(chunk, 2) % q
        symbols.append(idx)

    # For each symbol, pick an assignment (rotate through available ones)
    use_counter = {}
    assignments = []
    for sym_idx in symbols:
        K = alphabet[sym_idx]
        key = frozenset(K)
        avail = assignments_map.get(key, [])
        if avail:
            c = use_counter.get(sym_idx, 0)
            assign = avail[c % len(avail)]
            use_counter[sym_idx] = c + 1
        else:
            assign = np.random.randint(0, 8, N)
        assignments.append(assign)

    return assignments, symbols


def decode_image(image, alphabet, threshold=THRESHOLD):
    """
    Decode a message from an image.

    Returns (symbol_index, distance_to_nearest).
    """
    K_obs, _, _ = build_ric_from_image(image, GR, GC, threshold=threshold)

    best_idx = -1
    best_dist = float("inf")
    for i, K in enumerate(alphabet):
        d = incidence_distance(K_obs, K)
        if d < best_dist:
            best_dist = d
            best_idx = i

    return best_idx, best_dist, K_obs


def full_pipeline_test(num_trials=50, q=4, verbose=True):
    """
    Full test: build alphabet, encode, transform, decode.
    """
    print("=" * 60)
    print("  RIC Full Pipeline Test")
    print("=" * 60)

    # Step 1: Build achievable alphabet
    print("\n[1] Building achievable alphabet...")
    alphabet_full, assignments_full = build_achievable_alphabet(
        num_samples=2000, threshold=THRESHOLD, verbose=verbose
    )

    # Step 2: Select best q symbols
    print(f"\n[2] Selecting best {q} symbols...")
    alphabet, assignments_map, d_min = select_best_alphabet(
        alphabet_full, assignments_full, q=q
    )
    print(f"  Selected q={len(alphabet)}, d_min={d_min}")
    bps = int(np.log2(len(alphabet))) if len(alphabet) > 1 else 1
    print(f"  Bits per symbol: {bps}")

    for i, K in enumerate(alphabet):
        print(f"  K_{i}: {len(K)} edges, "
              f"num_assignments={len(assignments_map.get(frozenset(K), []))}")

    # Step 3: Encode and test
    print(f"\n[3] Encoding and testing ({num_trials} trials)...")

    transforms = [
        ("identity", lambda img: img),
        ("rot_15", lambda img: rotate_image(img, 15)),
        ("rot_30", lambda img: rotate_image(img, 30)),
        ("rot_45", lambda img: rotate_image(img, 45)),
        ("noise_10", lambda img: add_noise(img, 10)),
        ("noise_20", lambda img: add_noise(img, 20)),
        ("scale_0.9", lambda img: scale_image(img, 0.9)),
        ("scale_1.1", lambda img: scale_image(img, 1.1)),
    ]

    # Debug: check what graphs are actually produced
    print("\n  Debug - graph extraction stability:")
    test_assign = assignments_map.get(frozenset(alphabet[0]), [np.zeros(N, dtype=int)])[0]
    for tf_name, tf_func in transforms:
        img = assignment_to_image(test_assign)
        img_t = tf_func(img)
        K_t, _, _ = build_ric_from_image(img_t, GR, GC, threshold=THRESHOLD)
        d_to_K0 = incidence_distance(K_t, alphabet[0])
        print(f"    {tf_name:12s}: {len(K_t)} edges, d_I_to_K0={d_to_K0}")

    results = {name: [] for name, _ in transforms}

    for trial in range(num_trials):
        # Random message
        msg_len = bps * 3  # 3 symbols per trial
        message = "".join(str(np.random.randint(0, 2)) for _ in range(msg_len))

        assignments, symbols = encode_message(message, alphabet, assignments_map)

        for sym_idx, assign in enumerate(symbols):
            # Build image for this symbol
            target_K = alphabet[sym_idx]
            img = assignment_to_image(assignments[sym_idx])

            for tf_name, tf_func in transforms:
                img_t = tf_func(img)
                decoded_idx, dist, K_obs = decode_image(img_t, alphabet)
                correct = decoded_idx == sym_idx
                results[tf_name].append(correct)

    # Summary
    print(f"\n[4] Results:")
    print(f"  {'Transform':15s} {'Success':>10s} {'Status':>8s}")
    print(f"  {'-'*35}")
    for name, corrects in results.items():
        rate = sum(corrects) / max(len(corrects), 1)
        status = "OK" if rate > 0.9 else "MARGINAL" if rate > 0.5 else "FAIL"
        print(f"  {name:15s} {rate:9.3f} {status:>8s}")

    return results, alphabet, d_min


if __name__ == "__main__":
    t0 = time.time()
    print("RIC - Encoding with Achievable Alphabet\n")

    results, alpha, dmin = full_pipeline_test(num_trials=100, q=4)

    print(f"\n{'='*60}")
    print(f"  Total time: {time.time()-t0:.1f}s")
    print(f"{'='*60}")
