"""
RIC - Improved feature extraction and graph construction.

Goal: create features that produce well-separated graphs.
"""

import sys, os
import numpy as np
from PIL import Image, ImageFilter

sys.path.insert(0, os.path.dirname(__file__))


def compute_patch_features_v3(patch):
    """
    Improved features: stronger normalization and more discriminative.

    Features:
    1. Quadrant darkness (4): fraction of dark pixels in each quadrant
    2. Edge density by direction (4): horizontal, vertical, diag1, diag2
    3. Center vs border ratio (2): dark pixels center / border
    4. Intensity histogram (4): fraction in 4 intensity bands
    Total: 14 features
    """
    p = np.asarray(patch, dtype=np.float64)
    if p.max() > 1:
        p = p / 255.0
    h, w = p.shape
    dark = 1.0 - p  # 1 = dark, 0 = light

    feats = []

    # 1. Quadrant darkness (robust to rotation at 90°)
    hc, wc = h // 2, w // 2
    q_tl = dark[:hc, :wc].mean()
    q_tr = dark[:hc, wc:].mean()
    q_bl = dark[hc:, :wc].mean()
    q_br = dark[hc:, wc:].mean()
    feats.extend([q_tl, q_tr, q_bl, q_br])

    # 2. Edge density by direction (Sobel-like)
    gx = np.abs(np.diff(p, axis=1)).mean() if w > 1 else 0
    gy = np.abs(np.diff(p, axis=0)).mean() if h > 1 else 0
    gd1 = np.abs(np.diff(p, axis=0)[:, :-1] + np.diff(p, axis=1)[:-1, :]).mean() if h > 1 and w > 1 else 0
    gd2 = np.abs(np.diff(p, axis=0)[:, :-1] - np.diff(p, axis=1)[:-1, :]).mean() if h > 1 and w > 1 else 0
    feats.extend([gx, gy, gd1, gd2])

    # 3. Center vs border
    cm, cb = h // 4, w // 4
    center = dark[cm:h - cm, cb:w - cb].mean() if h > 2 * cm and w > 2 * cb else dark.mean()
    border_mask = np.ones_like(dark, dtype=bool)
    border_mask[cm:h - cm, cb:w - cb] = False
    border = dark[border_mask].mean() if border_mask.any() else 0
    feats.extend([center, border])

    # 4. Intensity histogram (4 bands)
    for lo, hi in [(0, 0.25), (0.25, 0.5), (0.5, 0.75), (0.75, 1.0)]:
        band = ((p >= lo) & (p < hi)).mean() if hi < 1.0 else ((p >= lo) & (p <= hi)).mean()
        feats.append(band)

    feats = np.array(feats, dtype=np.float64)

    # Normalize
    norm = np.linalg.norm(feats)
    if norm > 1e-10:
        feats = feats / norm
    return feats


def extract_patches_from_image(image, grid_rows, grid_cols, patch_size=48):
    """Extract patches from image grid."""
    img = np.asarray(image)
    if img.ndim == 3:
        img = img.mean(axis=2)
    h, w = img.shape
    ph, pw = h // grid_rows, w // grid_cols

    patches = []
    for r in range(grid_rows):
        for c in range(grid_cols):
            patch = img[r * ph:(r + 1) * ph, c * pw:(c + 1) * pw]
            patches.append(patch)
    return patches


def build_graph_v3(image, grid_rows, grid_cols, threshold=0.85,
                   feature_fn=compute_patch_features_v3):
    """
    Build relational graph with improved features.
    Returns: (K, features, R)
    """
    patches = extract_patches_from_image(image, grid_rows, grid_cols)
    feats = [feature_fn(p) for p in patches]
    n = len(feats)

    # Cosine similarity matrix
    R = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            ni, nj = np.linalg.norm(feats[i]), np.linalg.norm(feats[j])
            if ni > 1e-10 and nj > 1e-10:
                R[i, j] = np.dot(feats[i], feats[j]) / (ni * nj)

    # Threshold to graph
    K = []
    for i in range(n):
        for j in range(i + 1, n):
            if R[i, j] >= threshold:
                K.append((i, j))

    return K, feats, R


if __name__ == "__main__":
    # Test feature discrimination
    from image_test import generate_symbol_image

    print("Testing feature discrimination (v3)...")

    # Generate 8 symbols
    symbols = []
    for k in range(8):
        img = np.ones((48, 48), dtype=np.uint8) * 255
        c = 24
        m = 6
        if k == 0: img[m:c, m:48-m] = 0
        elif k == 1: img[c:48-m, m:48-m] = 0
        elif k == 2: img[m:48-m, m:c] = 0
        elif k == 3: img[m:48-m, c:48-m] = 0
        elif k == 4: img[m:c, m:c] = 0; img[c:48-m, c:48-m] = 0
        elif k == 5: img[m:c, c:48-m] = 0; img[c:48-m, m:c] = 0
        elif k == 6: img[c-1:c+2, m:48-m] = 0; img[m:48-m, c-1:c+2] = 0
        elif k == 7: img[m:m+2, m:48-m] = 0; img[48-m-2:48-m, m:48-m] = 0; img[m:48-m, m:m+2] = 0; img[m:48-m, 48-m-2:48-m] = 0
        symbols.append(img)

    feats = [compute_patch_features_v3(s) for s in symbols]

    print("\nPairwise cosine distances:")
    close_pairs = 0
    for i in range(8):
        for j in range(i + 1, 8):
            cos = np.dot(feats[i], feats[j])
            status = "CLOSE" if cos > 0.95 else "OK"
            if cos > 0.95:
                close_pairs += 1
            print(f"  {i}-{j}: cos={cos:.4f} [{status}]")
    print(f"\nClose pairs (>0.95): {close_pairs}/28")

    # Test graph diversity with different symbol arrangements
    print("\n\nGraph diversity test (2x3 grid, v3 features):")
    graphs = set()
    for trial in range(100):
        syms = np.random.randint(0, 8, 6)
        doc = np.ones((2 * 48, 3 * 48), dtype=np.uint8) * 255
        for idx in range(6):
            r, c = idx // 3, idx % 3
            y0, x0 = r * 48, c * 48
            doc[y0:y0+48, x0:x0+48] = symbols[syms[idx]]
        K, _, _ = build_graph_v3(doc, 2, 3, threshold=0.85)
        graphs.add(frozenset(K))
    print(f"  Unique graphs from 100 arrangements: {len(graphs)}")

    # Try different thresholds
    for thresh in [0.7, 0.75, 0.8, 0.85, 0.9, 0.95]:
        graphs = set()
        edge_counts = []
        for trial in range(100):
            syms = np.random.randint(0, 8, 6)
            doc = np.ones((2 * 48, 3 * 48), dtype=np.uint8) * 255
            for idx in range(6):
                r, c = idx // 3, idx % 3
                y0, x0 = r * 48, c * 48
                doc[y0:y0+48, x0:x0+48] = symbols[syms[idx]]
            K, _, _ = build_graph_v3(doc, 2, 3, threshold=thresh)
            graphs.add(frozenset(K))
            edge_counts.append(len(K))
        avg = np.mean(edge_counts)
        print(f"  thresh={thresh:.2f}: {len(graphs)} graphs, avg_edges={avg:.1f}")
