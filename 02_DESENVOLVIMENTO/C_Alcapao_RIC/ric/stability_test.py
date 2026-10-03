"""
RIC - Core question: Does the relational graph survive rotation?

Test: generate image -> build graph -> rotate -> rebuild graph -> compare.
"""

import sys, os, time
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))

from image_test import (
    generate_document_image, build_ric_from_image, rotate_image,
    add_noise, scale_image, generate_symbol_image, compute_patch_features
)
from graphs import incidence_distance

def test_graph_stability():
    """
    Core test: is the relational graph invariant to rotation?
    """
    print("=" * 60)
    print("  RIC Core Test: Graph Stability Under Transformation")
    print("=" * 60)

    GR, GC = 2, 3
    n = GR * GC
    region_size = 48

    # Generate document
    doc, symbols = generate_document_image(n, region_size=region_size)
    print(f"\nDocument: {doc.shape}, symbols: {symbols}")

    # Extract individual patches for visual comparison
    patch_h = doc.shape[0] // GR
    patch_w = doc.shape[1] // GC

    print(f"\nPatch size: {patch_h}x{patch_w}")

    # Build graph at different thresholds
    for THRESHOLD in [0.85, 0.90, 0.92, 0.95]:
        K_orig, feat_orig, R_orig = build_ric_from_image(doc, GR, GC, threshold=THRESHOLD)
        density = np.sum(R_orig) / (n * (n - 1))
        print(f"\n--- Threshold: {THRESHOLD} ---")
        print(f"  Original: {len(K_orig)} edges, density={density:.3f}")

        # Test transformations
        transforms = [
            ("rot_5", rotate_image(doc, 5)),
            ("rot_10", rotate_image(doc, 10)),
            ("rot_15", rotate_image(doc, 15)),
            ("rot_30", rotate_image(doc, 30)),
            ("rot_45", rotate_image(doc, 45)),
            ("noise_5", add_noise(doc, 5)),
            ("noise_10", add_noise(doc, 10)),
            ("noise_20", add_noise(doc, 20)),
            ("scale_0.9", scale_image(doc, 0.9)),
            ("scale_1.1", scale_image(doc, 1.1)),
        ]

        for name, transformed in transforms:
            K_t, feat_t, R_t = build_ric_from_image(transformed, GR, GC, threshold=THRESHOLD)
            d = incidence_distance(K_orig, K_t)
            edge_diff = abs(len(K_orig) - len(K_t))
            # Compare relation matrices
            r_diff = np.sum(np.abs(R_orig.astype(int) - R_t.astype(int)))
            r_total = R_orig.size

            status = "OK" if d <= 2 else "WARN" if d <= 5 else "FAIL"
            print(f"  {name:12s}: d_I={d:3d}, edges={len(K_t):2d}, "
                  f"edge_diff={edge_diff:2d}, R_diff={r_diff}/{r_total} [{status}]")

    return doc


def test_feature_invariance():
    """
    Test if patch features are actually rotation-invariant.
    """
    print("\n" + "=" * 60)
    print("  Feature Invariance Test")
    print("=" * 60)

    # Generate a symbol
    sym = generate_symbol_image(0, 48)  # circle

    angles = [0, 15, 30, 45, 90, 180]
    features = []
    for angle in angles:
        rotated = rotate_image(sym, angle)
        feat = compute_patch_features(rotated)
        features.append(feat)

    features = np.array(features)
    print(f"\nSymbol: circle (type 0)")
    print(f"Features at different rotations:")

    for i, angle in enumerate(angles):
        print(f"  {angle:3d} deg: {np.round(features[i], 3)}")

    # Compute pairwise distances
    print(f"\nPairwise cosine distances:")
    for i in range(len(angles)):
        for j in range(i + 1, len(angles)):
            cos_sim = np.dot(features[i], features[j]) / (
                np.linalg.norm(features[i]) * max(np.linalg.norm(features[j]), 1e-10)
            )
            print(f"  {angles[i]:3d} vs {angles[j]:3d}: cos={cos_sim:.4f}")

    # Test different symbol types
    print(f"\nSymbol discrimination (different types, no rotation):")
    for t in range(8):
        sym_t = generate_symbol_image(t, 48)
        feat_t = compute_patch_features(sym_t)
        print(f"  Type {t}: {np.round(feat_t, 3)}")


def test_alphabet_from_image():
    """
    Build alphabet from image patches and test encoding/decoding.
    """
    print("\n" + "=" * 60)
    print("  Alphabet From Image Test")
    print("=" * 60)

    n_symbols = 8
    GR, GC = 2, 4
    n = GR * GC
    region_size = 48

    # Generate multiple documents with different symbol arrangements
    num_docs = 20
    graphs = []
    for i in range(num_docs):
        doc, syms = generate_document_image(n, region_size=region_size)
        K, feat, R = build_ric_from_image(doc, GR, GC, threshold=0.92)
        graphs.append((K, feat, R, doc, syms))

    print(f"Generated {num_docs} documents")

    # Analyze graph distribution
    edge_counts = [len(g[0]) for g in graphs]
    print(f"Edge counts: min={min(edge_counts)}, max={max(edge_counts)}, "
          f"mean={np.mean(edge_counts):.1f}")

    # Check if graphs cluster by symbol type
    from graphs import compute_d_min
    all_K = [g[0] for g in graphs]
    d_min = compute_d_min(all_K)
    print(f"Min distance between any two document graphs: {d_min}")

    # Test: can we distinguish documents by their graphs?
    print(f"\nGraph uniqueness test:")
    unique_graphs = set()
    for K, _, _, _, _ in graphs:
        unique_graphs.add(K)
    print(f"  Unique graphs: {len(unique_graphs)}/{num_docs}")


if __name__ == "__main__":
    t0 = time.time()

    doc = test_graph_stability()
    test_feature_invariance()
    test_alphabet_from_image()

    print(f"\n{'='*60}")
    print(f"  Total time: {time.time()-t0:.1f}s")
    print(f"{'='*60}")
