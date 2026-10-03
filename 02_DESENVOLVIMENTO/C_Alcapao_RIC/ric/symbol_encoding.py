"""
RIC - Symbol Design and Encoding.

Goal: design visually distinct symbols that produce different graphs,
then implement encoding by modifying the image to reach a target graph.
"""

import sys, os, time
import numpy as np
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))

from image_test import (
    compute_patch_features, build_ric_from_image, rotate_image,
    add_noise, scale_image, generate_document_image
)
from graphs import incidence_distance, enumerate_graphs, compute_d_min


# ============================================================
#  Designed symbols: maximize visual distinction
# ============================================================

def make_symbol(kind, size=48):
    """
    Create 8 visually distinct symbols.

    Each designed to produce a UNIQUE feature vector.
    """
    img = np.ones((size, size), dtype=np.uint8) * 255
    c = size // 2
    m = size // 6  # margin

    if kind == 0:
        # TOP-LEFT filled
        img[m:c, m:c] = 0
    elif kind == 1:
        # BOTTOM-RIGHT filled
        img[c:size - m, c:size - m] = 0
    elif kind == 2:
        # TOP-RIGHT filled
        img[m:c, c:size - m] = 0
    elif kind == 3:
        # BOTTOM-LEFT filled
        img[c:size - m, m:c] = 0
    elif kind == 4:
        # FULL horizontal bar (center)
        img[c - m:c + m, m:size - m] = 0
    elif kind == 5:
        # FULL vertical bar (center)
        img[m:size - m, c - m:c + m] = 0
    elif kind == 6:
        # Checkerboard 2x2
        img[m:c, m:c] = 0
        img[c:size - m, c:size - m] = 0
    elif kind == 7:
        # Anti-diagonal filled
        for i in range(m, size - m):
            for j in range(m, size - m):
                if i + j >= size - m and i + j <= size + m:
                    img[i, j] = 0

    return img


def make_symbol_v2(kind, size=48):
    """
    Alternative symbol set with even more distinct features.
    Focus on quadrant patterns (rotation gives predictable changes).
    """
    img = np.ones((size, size), dtype=np.uint8) * 255
    c = size // 2
    m = size // 8

    if kind == 0:
        # Only top half dark
        img[m:c, m:size - m] = 0
    elif kind == 1:
        # Only bottom half dark
        img[c:size - m, m:size - m] = 0
    elif kind == 2:
        # Only left half dark
        img[m:size - m, m:c] = 0
    elif kind == 3:
        # Only right half dark
        img[m:size - m, c:size - m] = 0
    elif kind == 4:
        # Top-left AND bottom-right (diagonal)
        img[m:c, m:c] = 0
        img[c:size - m, c:size - m] = 0
    elif kind == 5:
        # Top-right AND bottom-left (anti-diagonal)
        img[m:c, c:size - m] = 0
        img[c:size - m, m:c] = 0
    elif kind == 6:
        # Cross (both center bars)
        img[c - 1:c + 2, m:size - m] = 0
        img[m:size - m, c - 1:c + 2] = 0
    elif kind == 7:
        # Border (frame)
        img[m:m + 2, m:size - m] = 0
        img[size - m - 2:size - m, m:size - m] = 0
        img[m:size - m, m:m + 2] = 0
        img[m:size - m, size - m - 2:size - m] = 0

    return img


# ============================================================
#  Test: do different symbols produce different graphs?
# ============================================================

def test_symbol_discrimination():
    """
    Test if different symbol arrangements produce different graphs.
    """
    print("=" * 60)
    print("  Test 1: Symbol Discrimination")
    print("=" * 60)

    GR, GC = 2, 3
    n = GR * GC
    THRESHOLD = 0.85

    # Test v1 symbols
    print("\n--- Symbol set v1 ---")
    graphs_v1 = set()
    for trial in range(50):
        syms = np.random.randint(0, 8, n)
        doc = np.ones((GR * 48, GC * 48), dtype=np.uint8) * 255
        for idx in range(n):
            r, c = idx // GC, idx % GC
            s = make_symbol(syms[idx], 48)
            y0, x0 = r * 48, c * 48
            doc[y0:y0 + 48, x0:x0 + 48] = s
        K, _, R = build_ric_from_image(doc, GR, GC, threshold=THRESHOLD)
        graphs_v1.add(K)

    print(f"  Unique graphs from 50 random symbol arrangements: {len(graphs_v1)}")

    # Test v2 symbols
    print("\n--- Symbol set v2 ---")
    graphs_v2 = set()
    for trial in range(50):
        syms = np.random.randint(0, 8, n)
        doc = np.ones((GR * 48, GC * 48), dtype=np.uint8) * 255
        for idx in range(n):
            r, c = idx // GC, idx % GC
            s = make_symbol_v2(syms[idx], 48)
            y0, x0 = r * 48, c * 48
            doc[y0:y0 + 48, x0:x0 + 48] = s
        K, _, R = build_ric_from_image(doc, GR, GC, threshold=THRESHOLD)
        graphs_v2.add(K)

    print(f"  Unique graphs from 50 random symbol arrangements: {len(graphs_v2)}")

    # Test with different thresholds
    print("\n--- Threshold sweep (v2) ---")
    for thresh in [0.5, 0.6, 0.7, 0.75, 0.8, 0.85, 0.9]:
        graphs = set()
        edge_counts = []
        for trial in range(50):
            syms = np.random.randint(0, 8, n)
            doc = np.ones((GR * 48, GC * 48), dtype=np.uint8) * 255
            for idx in range(n):
                r, c = idx // GC, idx % GC
                s = make_symbol_v2(syms[idx], 48)
                y0, x0 = r * 48, c * 48
                doc[y0:y0 + 48, x0:x0 + 48] = s
            K, _, R = build_ric_from_image(doc, GR, GC, threshold=thresh)
            graphs.add(K)
            edge_counts.append(len(K))
        avg_edges = np.mean(edge_counts)
        print(f"  thresh={thresh:.2f}: {len(graphs)} unique graphs, "
              f"avg_edges={avg_edges:.1f}")

    return graphs_v1, graphs_v2


def test_feature_separation():
    """
    Check if features actually separate different symbols.
    """
    print("\n" + "=" * 60)
    print("  Test 2: Feature Separation")
    print("=" * 60)

    print("\n--- v1 features ---")
    feats_v1 = []
    for k in range(8):
        s = make_symbol(k, 48)
        f = compute_patch_features(s)
        feats_v1.append(f)
        print(f"  Type {k}: {np.round(f, 3)}")

    print("\n--- v2 features ---")
    feats_v2 = []
    for k in range(8):
        s = make_symbol_v2(k, 48)
        f = compute_patch_features(s)
        feats_v2.append(f)
        print(f"  Type {k}: {np.round(f, 3)}")

    # Pairwise distances
    print("\n--- v2 pairwise cosine distances ---")
    for i in range(8):
        for j in range(i + 1, 8):
            cos = np.dot(feats_v2[i], feats_v2[j]) / (
                np.linalg.norm(feats_v2[i]) * np.linalg.norm(feats_v2[j])
            )
            if cos < 0.99:
                print(f"  {i} vs {j}: cos={cos:.4f}")

    # Count how many pairs are distinguishable
    distinguishable = 0
    for i in range(8):
        for j in range(i + 1, 8):
            cos = np.dot(feats_v2[i], feats_v2[j]) / (
                np.linalg.norm(feats_v2[i]) * np.linalg.norm(feats_v2[j])
            )
            if cos < 0.99:
                distinguishable += 1
    total = 8 * 7 // 2
    print(f"\n  Distinguishable pairs: {distinguishable}/{total}")


# ============================================================
#  Encoding: modify image to reach target graph
# ============================================================

def encode_to_graph(target_graph, n_vertices, grid_rows, grid_cols,
                    symbol_size=48, max_iter=1000, verbose=False):
    """
    Encode by finding symbol arrangement whose graph matches target.

    Strategy: greedy search over symbol assignments.
    """
    q = 8
    best_assignment = None
    best_distance = float("inf")

    # Try random assignments
    for trial in range(max_iter):
        assignment = np.random.randint(0, q, n_vertices)

        # Build image
        doc = np.ones((grid_rows * symbol_size, grid_cols * symbol_size),
                      dtype=np.uint8) * 255
        for idx in range(n_vertices):
            r, c = idx // grid_cols, idx % grid_cols
            s = make_symbol_v2(assignment[idx], symbol_size)
            y0, x0 = r * symbol_size, c * symbol_size
            doc[y0:y0 + symbol_size, x0:x0 + symbol_size] = s

        # Extract graph
        K, _, _ = build_ric_from_image(doc, grid_rows, grid_cols, threshold=0.7)

        # Distance to target
        d = incidence_distance(K, target_graph)
        if d < best_distance:
            best_distance = d
            best_assignment = assignment.copy()
            if verbose and trial % 100 == 0:
                print(f"    trial {trial}: d_I={d}")

    return best_assignment, best_distance


def full_encoding_test():
    """
    Full encoding test: choose target graph, encode, rotate, decode.
    """
    print("\n" + "=" * 60)
    print("  Test 3: Full Encoding Pipeline")
    print("=" * 60)

    GR, GC = 2, 3
    n = GR * GC
    THRESHOLD = 0.7

    # Build alphabet from random graphs
    all_graphs = enumerate_graphs(n)
    from alphabet import greedy_alphabet
    alpha, d_min = greedy_alphabet(all_graphs, 4, n)
    print(f"\nAlphabet: q={len(alpha)}, d_min={d_min}")

    # For each alphabet symbol, try to encode it in an image
    results = []
    for sym_idx, target_K in enumerate(alpha):
        print(f"\n--- Encoding symbol {sym_idx} ---")
        print(f"  Target: {len(target_K)} edges")

        # Greedy search for best symbol assignment
        best_assign = None
        best_dist = float("inf")

        for trial in range(200):
            assign = np.random.randint(0, 8, n)
            doc = np.ones((GR * 48, GC * 48), dtype=np.uint8) * 255
            for idx in range(n):
                r, c = idx // GC, idx % GC
                s = make_symbol_v2(assign[idx], 48)
                y0, x0 = r * 48, c * 48
                doc[y0:y0 + 48, x0:x0 + 48] = s

            K, _, _ = build_ric_from_image(doc, GR, GC, threshold=THRESHOLD)
            d = incidence_distance(K, target_K)
            if d < best_dist:
                best_dist = d
                best_assign = assign.copy()

        print(f"  Best encoding: d_I={best_dist}")

        if best_assign is not None:
            # Build the encoded image
            doc = np.ones((GR * 48, GC * 48), dtype=np.uint8) * 255
            for idx in range(n):
                r, c = idx // GC, idx % GC
                s = make_symbol_v2(best_assign[idx], 48)
                y0, x0 = r * 48, c * 48
                doc[y0:y0 + 48, x0:x0 + 48] = s

            # Test transformations
            transforms = [
                ("identity", doc),
                ("rot_15", rotate_image(doc, 15)),
                ("rot_30", rotate_image(doc, 30)),
                ("noise_10", add_noise(doc, 10)),
                ("scale_0.9", scale_image(doc, 0.9)),
            ]

            for name, transformed in transforms:
                K_t, _, _ = build_ric_from_image(transformed, GR, GC, threshold=THRESHOLD)
                d_orig = incidence_distance(K_t, target_K)

                # Decode
                decoded_idx = min(range(len(alpha)),
                                  key=lambda i: incidence_distance(K_t, alpha[i]))
                correct = decoded_idx == sym_idx
                status = "OK" if correct else "FAIL"
                print(f"    {name:12s}: d_I_to_target={d_orig:2d}, "
                      f"decoded={decoded_idx}, [{status}]")

                results.append({
                    "symbol": sym_idx,
                    "transform": name,
                    "d_I": d_orig,
                    "decoded": decoded_idx,
                    "correct": correct,
                })

    # Summary
    print(f"\n--- Summary ---")
    by_transform = {}
    for r in results:
        t = r["transform"]
        if t not in by_transform:
            by_transform[t] = []
        by_transform[t].append(r["correct"])

    for t, corrects in by_transform.items():
        rate = sum(corrects) / len(corrects)
        print(f"  {t:12s}: {sum(corrects)}/{len(corrects)} = {rate:.3f}")

    return results


if __name__ == "__main__":
    t0 = time.time()
    print("RIC - Symbol Design and Encoding Test\n")

    test_feature_separation()
    g1, g2 = test_symbol_discrimination()
    results = full_encoding_test()

    print(f"\n{'='*60}")
    print(f"  Total time: {time.time()-t0:.1f}s")
    print(f"{'='*60}")
