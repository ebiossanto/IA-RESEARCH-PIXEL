"""
RIC - Rotation-invariant features and equivariant decoding.

Abordagem A: Features invariantes a rotação
  - Histograma radial (anéis concêntricos)
  - Momentos angulares (Fourier magnitude)
  - LBP simplificado rotacional

Abordagem B: Decodificação equivariante
  - Testar 4 rotações (0°, 90°, 180°, 270°)
  - Voto majoritário
"""

import sys, os
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))


# ============================================================
#  Abordagem A: Features Invariantes a Rotação
# ============================================================

def compute_radial_histogram(patch, num_rings=8, num_bins=4):
    """
    Histograma radial: distribuição de intensidade em anéis concêntricos.

    Invariante a rotação por construção (usa apenas r, não θ).

    Returns: feature vector of length num_rings * num_bins
    """
    p = np.asarray(patch, dtype=np.float64)
    if p.max() > 1:
        p = p / 255.0
    h, w = p.shape

    # Centro e coordenadas polares
    cy, cx = (h - 1) / 2.0, (w - 1) / 2.0
    Y, X = np.ogrid[:h, :w]
    R = np.sqrt((Y - cy) ** 2 + (X - cx) ** 2)
    r_max = np.sqrt(cy ** 2 + cx ** 2)

    # Normalizar raio para [0, 1]
    R_norm = R / (r_max + 1e-10)

    # Bins de intensidade [0, 0.25), [0.25, 0.5), [0.5, 0.75), [0.75, 1.0]
    intensity_bins = np.digitize(p, bins=[0.25, 0.5, 0.75])  # 0,1,2,3

    features = []
    for ring in range(num_rings):
        r_lo = ring / num_rings
        r_hi = (ring + 1) / num_rings
        mask = (R_norm >= r_lo) & (R_norm < r_hi)

        if mask.sum() == 0:
            features.extend([0.0] * num_bins)
            continue

        # Contar pixels por bin de intensidade neste anel
        ring_pixels = intensity_bins[mask]
        for b in range(num_bins):
            frac = np.mean(ring_pixels == b)
            features.append(frac)

    features = np.array(features, dtype=np.float64)

    # Normalizar
    norm = np.linalg.norm(features)
    if norm > 1e-10:
        features = features / norm
    return features


def compute_angular_moments(patch, num_harmonics=4):
    """
    Momentos angulares via FFT radial.

    |F(k)| para k=1..num_harmonics é invariante a rotação
    (rotação só muda a fase, não a magnitude).

    Returns: feature vector of length num_harmonics
    """
    p = np.asarray(patch, dtype=np.float64)
    if p.max() > 1:
        p = p / 255.0
    h, w = p.shape

    # Centro
    cy, cx = (h - 1) / 2.0, (w - 1) / 2.0
    Y, X = np.ogrid[:h, :w]
    R = np.sqrt((Y - cy) ** 2 + (X - cx) ** 2)
    r_max = np.sqrt(cy ** 2 + cx ** 2)
    R_norm = R / (r_max + 1e-10)

    # Ângulo
    Theta = np.arctan2(Y - cy, X - cx)

    features = []
    for k in range(1, num_harmonics + 1):
        # e^{-ikθ} component
        real_part = np.sum(p * R_norm * np.cos(k * Theta))
        imag_part = np.sum(p * R_norm * np.sin(k * Theta))
        magnitude = np.sqrt(real_part ** 2 + imag_part ** 2)
        features.append(magnitude)

    features = np.array(features, dtype=np.float64)
    norm = np.linalg.norm(features)
    if norm > 1e-10:
        features = features / norm
    return features


def compute_rotation_invariant_features(patch):
    """
    Combinação de features invariantes a rotação.

    Total: 32 (radial) + 4 (angular) = 36 features
    """
    radial = compute_radial_histogram(patch, num_rings=8, num_bins=4)
    angular = compute_angular_moments(patch, num_harmonics=4)
    return np.concatenate([radial, angular])


# ============================================================
#  Abordagem B: Decodificação Equivariante
# ============================================================

def rotate_patch_grid(patches, grid_rows, grid_cols, k):
    """
    Rotaciona a grade de patches por k*90°.

    k=0: identidade
    k=1: 90° horário
    k=2: 180°
    k=3: 270° horário (90° anti-horário)

    Returns: nova lista de patches (mesmo conteúdo, reordenado)
    """
    if k == 0:
        return list(patches)

    # Reordenar índices da grade
    def idx(r, c):
        return r * grid_cols + c

    def unidx(i):
        return i // grid_cols, i % grid_cols

    n = grid_rows * grid_cols
    new_patches = [None] * n

    for i in range(n):
        r, c = unidx(i)

        if k == 1:  # 90° clockwise: (r,c) -> (c, grid_rows-1-r)
            nr, nc = c, grid_rows - 1 - r
        elif k == 2:  # 180°: (r,c) -> (grid_rows-1-r, grid_cols-1-c)
            nr, nc = grid_rows - 1 - r, grid_cols - 1 - c
        elif k == 3:  # 270° clockwise = 90° ccw: (r,c) -> (grid_cols-1-c, r)
            nr, nc = grid_cols - 1 - c, r
        else:
            nr, nc = r, c

        new_patches[idx(nr, nc)] = patches[i]

    return new_patches


def extract_patches(image, grid_rows, grid_cols):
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


def build_graph_from_patches(patches, threshold=0.75,
                             feature_fn=compute_rotation_invariant_features):
    """Build relational graph from list of patches."""
    feats = [feature_fn(p) for p in patches]
    n = len(feats)

    # Cosine similarity
    R = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            ni, nj = np.linalg.norm(feats[i]), np.linalg.norm(feats[j])
            if ni > 1e-10 and nj > 1e-10:
                R[i, j] = np.dot(feats[i], feats[j]) / (ni * nj)

    # Threshold to graph (frozenset of frozensets)
    K = set()
    for i in range(n):
        for j in range(i + 1, n):
            if R[i, j] >= threshold:
                K.add(frozenset({i, j}))

    return frozenset(K), feats, R


def build_graph_equivariant(image, grid_rows, grid_cols, threshold=0.75,
                            feature_fn=compute_rotation_invariant_features,
                            num_rotations=4):
    """
    Build graph using equivariant approach:
    - Try k=0,1,2,3 (0°, 90°, 180°, 270°)
    - Return the graph from k=0 (canonical)
    - Also return graphs from other rotations for voting
    """
    patches = extract_patches(image, grid_rows, grid_cols)

    graphs = []
    for k in range(num_rotations):
        rotated_patches = rotate_patch_grid(patches, grid_rows, grid_cols, k)
        K, _, _ = build_graph_from_patches(rotated_patches, threshold, feature_fn)
        graphs.append(K)

    # Canonical: k=0
    return graphs[0], graphs


def decode_equivariant(image, alphabet, grid_rows, grid_cols, threshold=0.75,
                       feature_fn=compute_rotation_invariant_features):
    """
    Equivariant decoding:
    1. Extract graph for each of 4 rotations
    2. For each rotation, find nearest alphabet symbol
    3. Majority vote across rotations

    Returns: (decoded_idx, votes, all_distances)
    """
    patches = extract_patches(image, grid_rows, grid_cols)

    # Extract graph for each rotation
    graphs = []
    for k in range(4):
        rotated = rotate_patch_grid(patches, grid_rows, grid_cols, k)
        K, _, _ = build_graph_from_patches(rotated, threshold, feature_fn)
        graphs.append(K)

    # Decode each rotation
    votes = []
    distances_per_rotation = []
    for K in graphs:
        best_idx = -1
        best_dist = float("inf")
        dists = []
        for i, K_alpha in enumerate(alphabet):
            d = len(K.symmetric_difference(K_alpha))
            dists.append(d)
            if d < best_dist:
                best_dist = d
                best_idx = i
        votes.append(best_idx)
        distances_per_rotation.append(dists)

    # Majority vote
    from collections import Counter
    vote_counts = Counter(votes)
    decoded_idx = vote_counts.most_common(1)[0][0]

    return decoded_idx, votes, distances_per_rotation


# ============================================================
#  Test Functions
# ============================================================

def test_rotation_invariance(num_symbols=8, angles=None):
    """
    Test if features are rotation-invariant.
    """
    if angles is None:
        angles = [0, 15, 30, 45, 60, 90, 120, 180]

    print("=" * 60)
    print("  Teste A: Invariância a Rotação das Features")
    print("=" * 60)

    # Create test symbols
    symbols = []
    for k in range(num_symbols):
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

    # Test invariance: same symbol at different angles should have same features
    print("\n  Distância cosseno entre features da mesma rotação:")
    print(f"  {'Símbolo':>8s}", end="")
    for a in angles:
        print(f"  {a:>5d}°", end="")
    print()

    for k in range(num_symbols):
        f0 = compute_rotation_invariant_features(symbols[k])
        print(f"  {k:>8d}", end="")

        for angle in angles:
            if angle == 0:
                print(f"  {'-':>5s}", end="")
                continue

            # Rotate symbol
            from PIL import Image
            pil_img = Image.fromarray(symbols[k])
            rotated = pil_img.rotate(angle, expand=False, fillcolor=255)
            rot_np = np.array(rotated)

            f_rot = compute_rotation_invariant_features(rot_np)
            cos = np.dot(f0, f_rot) / (np.linalg.norm(f0) * np.linalg.norm(f_rot) + 1e-10)
            print(f"  {cos:.3f}", end="")
        print()

    # Compare with v3 features
    print("\n  Comparação: features v3 (não-invariantes):")
    from features_v3 import compute_patch_features_v3
    print(f"  {'Símbolo':>8s}", end="")
    for a in angles:
        print(f"  {a:>5d}°", end="")
    print()

    for k in range(num_symbols):
        f0 = compute_patch_features_v3(symbols[k])
        print(f"  {k:>8d}", end="")

        for angle in angles:
            if angle == 0:
                print(f"  {'-':>5s}", end="")
                continue

            from PIL import Image
            pil_img = Image.fromarray(symbols[k])
            rotated = pil_img.rotate(angle, expand=False, fillcolor=255)
            rot_np = np.array(rotated)

            f_rot = compute_patch_features_v3(rot_np)
            cos = np.dot(f0, f_rot) / (np.linalg.norm(f0) * np.linalg.norm(f_rot) + 1e-10)
            print(f"  {cos:.3f}", end="")
        print()


def test_discrimination_with_invariant_features(num_symbols=8):
    """
    Test if invariant features still discriminate different symbols.
    """
    print("\n" + "=" * 60)
    print("  Teste: Discriminação com Features Invariantes")
    print("=" * 60)

    symbols = []
    for k in range(num_symbols):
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

    feats = [compute_rotation_invariant_features(s) for s in symbols]

    close_pairs = 0
    print("\n  Pares com cosseno > 0.95 (indistinguíveis):")
    for i in range(num_symbols):
        for j in range(i + 1, num_symbols):
            cos = np.dot(feats[i], feats[j]) / (
                np.linalg.norm(feats[i]) * np.linalg.norm(feats[j]) + 1e-10
            )
            if cos > 0.95:
                close_pairs += 1
                print(f"    {i}-{j}: {cos:.4f}")

    total = num_symbols * (num_symbols - 1) // 2
    print(f"\n  Pares próximos: {close_pairs}/{total}")
    print(f"  Pares distinguíveis: {total - close_pairs}/{total}")


def test_graph_diversity_invariant(num_trials=100, threshold=0.75):
    """
    Test graph diversity with invariant features.
    """
    print("\n" + "=" * 60)
    print("  Teste: Diversidade de Grafos com Features Invariantes")
    print("=" * 60)

    GR, GC = 2, 3
    N = GR * GC

    graphs = set()
    for trial in range(num_trials):
        syms = np.random.randint(0, 8, N)
        doc = np.ones((GR * 48, GC * 48), dtype=np.uint8) * 255
        for idx in range(N):
            r, c = idx // GC, idx % GC
            # Simple symbols
            k = syms[idx]
            img = np.ones((48, 48), dtype=np.uint8) * 255
            cc = 24
            m = 6
            if k == 0: img[m:cc, m:48-m] = 0
            elif k == 1: img[cc:48-m, m:48-m] = 0
            elif k == 2: img[m:48-m, m:cc] = 0
            elif k == 3: img[m:48-m, cc:48-m] = 0
            elif k == 4: img[m:cc, m:cc] = 0; img[cc:48-m, cc:48-m] = 0
            elif k == 5: img[m:cc, cc:48-m] = 0; img[cc:48-m, m:cc] = 0
            elif k == 6: img[cc-1:cc+2, m:48-m] = 0; img[m:48-m, cc-1:cc+2] = 0
            elif k == 7: img[m:m+2, m:48-m] = 0; img[48-m-2:48-m, m:48-m] = 0; img[m:48-m, m:m+2] = 0; img[m:48-m, 48-m-2:48-m] = 0
            y0, x0 = r * 48, c * 48
            doc[y0:y0+48, x0:x0+48] = img

        K, _, _ = build_graph_from_patches(
            extract_patches(doc, GR, GC), threshold
        )
        graphs.add(K)

    print(f"  Grafos únicos de {num_trials} arranjos: {len(graphs)}")

    # Compare with v3
    from features_v3 import build_graph_v3
    graphs_v3 = set()
    for trial in range(num_trials):
        syms = np.random.randint(0, 8, N)
        doc = np.ones((GR * 48, GC * 48), dtype=np.uint8) * 255
        for idx in range(N):
            r, c = idx // GC, idx % GC
            k = syms[idx]
            img = np.ones((48, 48), dtype=np.uint8) * 255
            cc = 24
            m = 6
            if k == 0: img[m:cc, m:48-m] = 0
            elif k == 1: img[cc:48-m, m:48-m] = 0
            elif k == 2: img[m:48-m, m:cc] = 0
            elif k == 3: img[m:48-m, cc:48-m] = 0
            elif k == 4: img[m:cc, m:cc] = 0; img[cc:48-m, cc:48-m] = 0
            elif k == 5: img[m:cc, cc:48-m] = 0; img[cc:48-m, m:cc] = 0
            elif k == 6: img[cc-1:cc+2, m:48-m] = 0; img[m:48-m, cc-1:cc+2] = 0
            elif k == 7: img[m:m+2, m:48-m] = 0; img[48-m-2:48-m, m:48-m] = 0; img[m:48-m, m:m+2] = 0; img[m:48-m, 48-m-2:48-m] = 0
            y0, x0 = r * 48, c * 48
            doc[y0:y0+48, x0:x0+48] = img

        K_v3, _, _ = build_graph_v3(doc, GR, GC, threshold=0.75)
        graphs_v3.add(frozenset(frozenset(e) for e in K_v3))

    print(f"  Grafos únicos com features v3: {len(graphs_v3)}")


def make_symbol_novel(kind, size=48):
    """
    8 symbols that are NOT rotations of each other.

    Designed so rotation-invariant features can still discriminate them.
    """
    img = np.ones((size, size), dtype=np.uint8) * 255
    c = size // 2
    m = size // 8

    if kind == 0:
        # Solid square (center filled)
        img[m:size-m, m:size-m] = 0
    elif kind == 1:
        # Empty (all white) - minimal
        pass
    elif kind == 2:
        # Horizontal stripes
        for i in range(m, size-m, 6):
            img[i:i+3, m:size-m] = 0
    elif kind == 3:
        # Vertical stripes
        for j in range(m, size-m, 6):
            img[m:size-m, j:j+3] = 0
    elif kind == 4:
        # Checkerboard 4x4
        block = (size - 2*m) // 4
        for bi in range(4):
            for bj in range(4):
                if (bi + bj) % 2 == 0:
                    y0 = m + bi * block
                    x0 = m + bj * block
                    img[y0:y0+block, x0:x0+block] = 0
    elif kind == 5:
        # Circle (center filled)
        Y, X = np.ogrid[:size, :size]
        r = size // 3
        mask = (Y - c) ** 2 + (X - c) ** 2 <= r ** 2
        img[mask] = 0
    elif kind == 6:
        # X shape (diagonal cross)
        for i in range(m, size-m):
            img[i, i] = 0
            img[i, size-1-i] = 0
        # Thicken
        for i in range(m, size-m):
            if i+1 < size-m:
                img[i, i+1] = 0
                img[i+1, i] = 0
                img[i, size-2-i] = 0
                img[i+1, size-1-i] = 0
    elif kind == 7:
        # Plus sign (thick cross)
        t = size // 8
        img[c-t:c+t, m:size-m] = 0
        img[m:size-m, c-t:c+t] = 0

    return img


def test_novel_symbols_discrimination(num_symbols=8):
    """
    Test discrimination of novel symbols with invariant features.
    """
    print("\n" + "=" * 60)
    print("  Teste: Símbolos Novos + Features Invariantes")
    print("=" * 60)

    symbols = [make_symbol_novel(k) for k in range(num_symbols)]
    feats = [compute_rotation_invariant_features(s) for s in symbols]

    close_pairs = 0
    print("\n  Pares com cosseno > 0.95 (indistinguíveis):")
    for i in range(num_symbols):
        for j in range(i + 1, num_symbols):
            cos = np.dot(feats[i], feats[j]) / (
                np.linalg.norm(feats[i]) * np.linalg.norm(feats[j]) + 1e-10
            )
            if cos > 0.95:
                close_pairs += 1
                print(f"    {i}-{j}: {cos:.4f}")

    total = num_symbols * (num_symbols - 1) // 2
    print(f"\n  Pares próximos: {close_pairs}/{total}")
    print(f"  Pares distinguíveis: {total - close_pairs}/{total}")

    # Test rotation invariance
    print("\n  Invariância a rotação (mesmo símbolo):")
    from PIL import Image
    angles = [0, 45, 90, 135, 180]
    print(f"  {'Símbolo':>8s}", end="")
    for a in angles:
        print(f"  {a:>5d}°", end="")
    print()

    for k in range(num_symbols):
        f0 = feats[k]
        print(f"  {k:>8d}", end="")
        for angle in angles:
            if angle == 0:
                print(f"  {'-':>5s}", end="")
                continue
            pil_img = Image.fromarray(symbols[k])
            rotated = pil_img.rotate(angle, expand=False, fillcolor=255)
            f_rot = compute_rotation_invariant_features(np.array(rotated))
            cos = np.dot(f0, f_rot) / (np.linalg.norm(f0) * np.linalg.norm(f_rot) + 1e-10)
            print(f"  {cos:.3f}", end="")
        print()

    # Graph diversity
    print("\n  Diversidade de grafos (100 arranjos, 2x3 grid):")
    GR, GC = 2, 3
    N = GR * GC
    graphs = set()
    for trial in range(100):
        syms = np.random.randint(0, num_symbols, N)
        doc = np.ones((GR * 48, GC * 48), dtype=np.uint8) * 255
        for idx in range(N):
            r, c = idx // GC, idx % GC
            s = make_symbol_novel(syms[idx])
            y0, x0 = r * 48, c * 48
            doc[y0:y0+48, x0:x0+48] = s
        K, _, _ = build_graph_from_patches(extract_patches(doc, GR, GC), 0.75)
        graphs.add(K)
    print(f"    Unique graphs: {len(graphs)}")


if __name__ == "__main__":
    print("RIC - Abordagens A e B: Invariância e Equivariância\n")

    test_rotation_invariance()
    test_discrimination_with_invariant_features()
    test_novel_symbols_discrimination()
    test_graph_diversity_invariant()
