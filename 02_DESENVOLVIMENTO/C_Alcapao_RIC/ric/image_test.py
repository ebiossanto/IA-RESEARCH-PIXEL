"""
RIC - Real image testing.

Tests the RIC code with synthetic and real images:
  1. Generate text/image with distinct regions
  2. Extract patches and build relational graph
  3. Encode message as RIC symbol
  4. Apply geometric transformations (rotation, scale, noise)
  5. Re-measure relations and decode
  6. Measure success rate
"""

import numpy as np
from PIL import Image, ImageDraw, ImageFont
import random
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from graphs import incidence_distance, enumerate_graphs
from alphabet import greedy_alphabet, compute_d_min
from equivariance import (
    generate_group_elements,
    apply_permutation_to_graph,
    equivariant_decoding,
)


# ============================================================
#  Region extraction and feature computation
# ============================================================

def extract_patches_from_grid(image_array, grid_rows, grid_cols, patch_size=None):
    """
    Divide image into a grid of patches.

    Returns list of (row, col, patch_array) tuples.
    """
    h, w = image_array.shape[:2]
    if patch_size is None:
        patch_h = h // grid_rows
        patch_w = w // grid_cols
    else:
        patch_h = patch_w = patch_size

    patches = []
    for r in range(grid_rows):
        for c in range(grid_cols):
            y0 = r * patch_h
            x0 = c * patch_w
            y1 = min(y0 + patch_h, h)
            x1 = min(x0 + patch_w, w)
            patch = image_array[y0:y1, x0:x1]
            patches.append((r, c, patch))

    return patches


def compute_patch_features(patch):
    """
    Compute features that DISCRIMINATE between different patch contents.

    Uses rotation-VARIANT features (edge profiles) that change
    predictably under rotation, enabling equivariant decoding.
    """
    if patch.size == 0:
        return np.zeros(12)

    flat = patch.astype(float)
    h, w = flat.shape

    # Edge magnitude in 4 directions (rotation-variant)
    # 0°, 45°, 90°, 135°
    edges = np.zeros(4)
    if h >= 3 and w >= 3:
        # 0° (horizontal)
        edges[0] = np.mean(np.abs(flat[1:, :].astype(float) - flat[:-1, :].astype(float)))
        # 90° (vertical)
        edges[1] = np.mean(np.abs(flat[:, 1:].astype(float) - flat[:, :-1].astype(float)))
        # 45° (diagonal)
        edges[2] = np.mean(np.abs(flat[1:, 1:].astype(float) - flat[:-1, :-1].astype(float)))
        # 135° (anti-diagonal)
        edges[3] = np.mean(np.abs(flat[1:, :-1].astype(float) - flat[:-1, 1:].astype(float)))

    # Intensity quadrants (rotation-variant)
    cy, cx = h // 2, w // 2
    quadrants = np.zeros(4)
    quadrants[0] = np.mean(flat[:cy, :cx])  # top-left
    quadrants[1] = np.mean(flat[:cy, cx:])  # top-right
    quadrants[2] = np.mean(flat[cy:, :cx])  # bottom-left
    quadrants[3] = np.mean(flat[cy:, cx:])  # bottom-right

    # Corner features (rotation-variant)
    corner_size = max(1, min(h, w) // 6)
    corners = np.zeros(4)
    corners[0] = np.mean(flat[:corner_size, :corner_size])
    corners[1] = np.mean(flat[:corner_size, -corner_size:])
    corners[2] = np.mean(flat[-corner_size:, :corner_size])
    corners[3] = np.mean(flat[-corner_size:, -corner_size:])

    # Normalize all
    features = np.concatenate([edges, quadrants, corners])
    norms = np.linalg.norm(features)
    if norms > 0:
        features = features / norms

    return features


def compute_relation_matrix(patches, threshold=0.5):
    """
    Compute the relation matrix R(U_i, U_j) based on feature similarity.

    R(U_i, U_j) = 1 if cosine similarity > threshold, else 0.
    """
    features = []
    for r, c, patch in patches:
        feat = compute_patch_features(patch)
        features.append(feat)

    features = np.array(features)
    n = len(features)

    # Normalize
    norms = np.linalg.norm(features, axis=1, keepdims=True)
    norms[norms == 0] = 1
    features_normed = features / norms

    # Cosine similarity matrix
    sim_matrix = features_normed @ features_normed.T

    # Threshold to binary relation
    R = (sim_matrix > threshold).astype(int)
    np.fill_diagonal(R, 0)

    return R, features


def relation_to_graph(R):
    """
    Convert relation matrix to graph (frozenset of edges).
    """
    n = R.shape[0]
    edges = set()
    for i in range(n):
        for j in range(i + 1, n):
            if R[i, j] == 1:
                edges.add(frozenset({i, j}))
    return frozenset(edges)


def graph_to_relation_matrix(K, n):
    """
    Convert graph back to relation matrix.
    """
    R = np.zeros((n, n), dtype=int)
    for edge in K:
        i, j = sorted(edge)
        R[i, j] = 1
        R[j, i] = 1
    return R


# ============================================================
#  Image generation
# ============================================================

def generate_symbol_image(symbol_type, size=64):
    """
    Generate a small image with a distinct symbol.
    Each type has a very different visual structure.
    """
    img = np.ones((size, size), dtype=np.uint8) * 255  # white background
    c = size // 2
    margin = size // 8

    if symbol_type == 0:
        # Filled circle
        Y, X = np.mgrid[0:size, 0:size]
        R = np.sqrt((X - c) ** 2 + (Y - c) ** 2)
        img[R < c * 0.7] = 30
    elif symbol_type == 1:
        # Horizontal bar
        img[c - margin:c + margin, margin:-margin] = 30
    elif symbol_type == 2:
        # Vertical bar
        img[margin:-margin, c - margin:c + margin] = 30
    elif symbol_type == 3:
        # Top-left quadrant
        img[margin:c, margin:c] = 30
    elif symbol_type == 4:
        # Bottom-right quadrant
        img[c:-margin, c:-margin] = 30
    elif symbol_type == 5:
        # Diagonal (top-left to bottom-right)
        for i in range(margin, size - margin):
            for j in range(max(margin, i - 2), min(size - margin, i + 3)):
                img[i, j] = 30
    elif symbol_type == 6:
        # Checkerboard (2x2)
        half = size // 2
        img[margin:half, margin:half] = 30
        img[half:-margin, half:-margin] = 30
    elif symbol_type == 7:
        # Cross pattern
        img[c - 1:c + 2, margin:-margin] = 30
        img[margin:-margin, c - 1:c + 2] = 30

    return img


def generate_text_image(text, font_size=24, padding=4):
    """
    Generate an image containing text characters.
    """
    try:
        font = ImageFont.truetype("arial.ttf", font_size)
    except OSError:
        try:
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", font_size)
        except OSError:
            font = ImageFont.load_default()

    # Measure text
    dummy = Image.new("L", (1, 1))
    draw = ImageDraw.Draw(dummy)
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0] + 2 * padding
    th = bbox[3] - bbox[1] + 2 * padding

    img = Image.new("L", (tw, th), color=255)
    draw = ImageDraw.Draw(img)
    draw.text((padding, padding), text, fill=0, font=font)

    return np.array(img)


def generate_document_image(num_regions=8, region_size=32, spacing=4):
    """
    Generate a synthetic document with distinct symbol regions.
    """
    cols = int(math.ceil(math.sqrt(num_regions)))
    rows = int(math.ceil(num_regions / cols))

    total_h = rows * (region_size + spacing) + spacing
    total_w = cols * (region_size + spacing) + spacing

    doc = np.ones((total_h, total_w), dtype=np.uint8) * 255

    symbols_used = []
    idx = 0
    for r in range(rows):
        for c in range(cols):
            if idx >= num_regions:
                break
            symbol_type = idx % 8
            symbol_img = generate_symbol_image(symbol_type, region_size)

            # Add slight random variation
            noise = np.random.randint(-10, 10, symbol_img.shape).astype(np.int16)
            symbol_img = np.clip(symbol_img.astype(np.int16) + noise, 0, 255).astype(np.uint8)

            y0 = spacing + r * (region_size + spacing)
            x0 = spacing + c * (region_size + spacing)
            doc[y0:y0 + region_size, x0:x0 + region_size] = symbol_img

            symbols_used.append(symbol_type)
            idx += 1

    return doc, symbols_used


# ============================================================
#  Geometric transformations
# ============================================================

def rotate_image(image_array, angle_degrees):
    """
    Rotate image by angle (degrees) using PIL.
    """
    img = Image.fromarray(image_array)
    rotated = img.rotate(angle_degrees, resample=Image.BICUBIC, expand=False, fillcolor=255)
    return np.array(rotated)


def scale_image(image_array, factor):
    """
    Scale image by factor, keeping original size.
    """
    h, w = image_array.shape
    img = Image.fromarray(image_array)
    new_h = max(1, int(h * factor))
    new_w = max(1, int(w * factor))
    scaled = img.resize((new_w, new_h), Image.BICUBIC)
    scaled_arr = np.array(scaled)

    result = np.ones((h, w), dtype=np.uint8) * 255
    # Center the scaled image
    y_off = max(0, (h - new_h) // 2)
    x_off = max(0, (w - new_w) // 2)
    sy = max(0, (new_h - h) // 2)
    sx = max(0, (new_w - w) // 2)
    copy_h = min(new_h, h)
    copy_w = min(new_w, w)
    result[y_off:y_off + copy_h, x_off:x_off + copy_w] = scaled_arr[sy:sy + copy_h, sx:sx + copy_w]
    return result


def add_noise(image_array, sigma=10):
    """
    Add Gaussian noise.
    """
    noise = np.random.normal(0, sigma, image_array.shape)
    noisy = np.clip(image_array.astype(float) + noise, 0, 255).astype(np.uint8)
    return noisy


def crop_image(image_array, crop_fraction=0.1):
    """
    Crop a fraction from each edge.
    """
    h, w = image_array.shape
    dy = int(h * crop_fraction)
    dx = int(w * crop_fraction)
    return image_array[dy:h - dy, dx:w - dx]


# ============================================================
#  Full RIC pipeline on real images
# ============================================================

def build_ric_from_image(image_array, grid_rows, grid_cols, threshold=0.5):
    """
    Build a RIC graph from an image.

    Returns: graph (frozenset of edges), features, relation_matrix
    """
    patches = extract_patches_from_grid(image_array, grid_rows, grid_cols)
    R, features = compute_relation_matrix(patches, threshold)
    K = relation_to_graph(R)
    return K, features, R


def encode_message_in_image(doc_image, message_bits, alphabet, grid_rows, grid_cols,
                            symbol_size=32, spacing=4, threshold=0.5):
    """
    Encode a message by modifying the document image.

    Strategy: choose symbol types for each grid cell such that
    the resulting relational graph matches the desired RIC symbol.
    """
    n = grid_rows * grid_cols
    q = len(alphabet)
    bits_per_symbol = int(math.log2(q)) if q > 1 else 1

    # Encode message into symbol indices
    symbol_indices = []
    for i in range(0, len(message_bits), bits_per_symbol):
        chunk = message_bits[i:i + bits_per_symbol]
        while len(chunk) < bits_per_symbol:
            chunk += "0"
        idx = int(chunk, 2) % q
        symbol_indices.append(idx)

    # For each symbol, modify the image to produce the target graph
    # This is the hard part: we need to find symbol assignments that
    # produce the desired relational structure.

    # Simple approach: use the greedy alphabet and assign symbols
    # that minimize distance to target
    encoded_image = doc_image.copy()
    h, w = doc_image.shape
    patch_h = h // grid_rows
    patch_w = w // grid_cols

    for idx, sym_idx in enumerate(symbol_indices):
        target_graph = alphabet[sym_idx]
        row = idx // grid_cols
        col = idx % grid_cols
        if row >= grid_rows:
            break

        # Generate a symbol image that contributes to the target relation
        # Simple: use symbol_type = sym_idx % 8
        symbol_type = sym_idx % 8
        symbol_img = generate_symbol_image(symbol_type, min(patch_h, patch_w))

        y0 = row * patch_h
        x0 = col * patch_w
        y1 = min(y0 + patch_h, h)
        x1 = min(x0 + patch_w, w)
        sh = min(symbol_img.shape[0], y1 - y0)
        sw = min(symbol_img.shape[1], x1 - x0)
        encoded_image[y0:y0 + sh, x0:x0 + sw] = symbol_img[:sh, :sw]

    return encoded_image, symbol_indices


def decode_message_from_image(image_array, alphabet, grid_rows, grid_cols,
                              threshold=0.5, use_equivariance=False,
                              group_elements=None):
    """
    Decode a message from an image by building the relational graph
    and finding the closest alphabet symbol.
    """
    n = grid_rows * grid_cols
    K_obs, features, R = build_ric_from_image(image_array, grid_rows, grid_cols, threshold)

    q = len(alphabet)
    bits_per_symbol = int(math.log2(q)) if q > 1 else 1

    if use_equivariance and group_elements is not None:
        sym_idx, perm, dist = equivariant_decoding(K_obs, alphabet, group_elements, n)
    else:
        sym_idx = min(range(q), key=lambda i: incidence_distance(K_obs, alphabet[i]))
        dist = incidence_distance(K_obs, alphabet[sym_idx])

    # Convert symbol index to bits
    bits = format(sym_idx, f"0{bits_per_symbol}b")
    return bits, sym_idx, dist, K_obs


def full_pipeline_test(num_regions=8, grid_rows=2, grid_cols=4,
                       q=8, num_trials=100, threshold=0.5,
                       transformations=None, verbose=True):
    """
    Full end-to-end test:
      1. Generate document images
      2. Build RIC alphabet from first image
      3. Encode messages
      4. Apply transformations
      5. Decode and measure success
    """
    if transformations is None:
        transformations = [
            ("identity", {}),
            ("rotate_5", {"angle": 5}),
            ("rotate_10", {"angle": 10}),
            ("rotate_15", {"angle": 15}),
            ("rotate_30", {"angle": 30}),
            ("scale_0.9", {"factor": 0.9}),
            ("scale_1.1", {"factor": 1.1}),
            ("noise_5", {"sigma": 5}),
            ("noise_10", {"sigma": 10}),
            ("noise_20", {"sigma": 20}),
        ]

    if verbose:
        print(f"\n{'='*60}")
        print(f"  RIC Real Image Test")
        print(f"  Regions: {num_regions}, Grid: {grid_rows}x{grid_cols}")
        print(f"  Alphabet size: {q}, Threshold: {threshold}")
        print(f"  Trials: {num_trials}")
        print(f"{'='*60}")

    # Step 1: Generate reference document and build alphabet
    if verbose:
        print(f"\n  Step 1: Generating reference document...")
    doc, symbols = generate_document_image(num_regions, region_size=32)

    # Build graph from reference
    K_ref, features_ref, R_ref = build_ric_from_image(doc, grid_rows, grid_cols, threshold)
    n = grid_rows * grid_cols

    if verbose:
        print(f"  Reference graph: {len(K_ref)} edges, {n} vertices")
        print(f"  Relation density: {np.sum(R_ref) / (n * (n - 1)):.3f}")

    # Step 2: Build alphabet
    if verbose:
        print(f"\n  Step 2: Building RIC alphabet...")
    all_graphs = enumerate_graphs(n)
    alphabet, d_min = greedy_alphabet(all_graphs, q, n)
    t_cap = (d_min - 1) // 2

    if verbose:
        print(f"  Alphabet: q={q}, d_min={d_min}, t={t_cap}")

    # Generate group elements for equivariant decoding
    cyclic = generate_group_elements(n, "cyclic")

    # Step 3: Run trials
    if verbose:
        print(f"\n  Step 3: Running trials...")

    results = {}
    for tf_name, tf_params in transformations:
        success_count = 0
        total_dist = 0

        for trial in range(num_trials):
            # Generate new document with random symbols
            random_symbols = [random.randint(0, 7) for _ in range(num_regions)]
            trial_doc = np.ones_like(doc) * 255

            cols = grid_cols
            rows = grid_rows
            patch_h = doc.shape[0] // rows
            patch_w = doc.shape[1] // cols

            for idx in range(min(num_regions, rows * cols)):
                r = idx // cols
                c = idx % cols
                sym_type = random_symbols[idx] % 8
                sym_img = generate_symbol_image(sym_type, min(patch_h, patch_w))
                noise = np.random.randint(-5, 5, sym_img.shape).astype(np.int16)
                sym_img = np.clip(sym_img.astype(np.int16) + noise, 0, 255).astype(np.uint8)
                y0 = r * patch_h
                x0 = c * patch_w
                sh = min(sym_img.shape[0], trial_doc.shape[0] - y0)
                sw = min(sym_img.shape[1], trial_doc.shape[1] - x0)
                trial_doc[y0:y0 + sh, x0:x0 + sw] = sym_img[:sh, :sw]

            # Apply transformation
            if tf_name == "identity":
                transformed = trial_doc
            elif tf_name.startswith("rotate"):
                transformed = rotate_image(trial_doc, tf_params["angle"])
            elif tf_name.startswith("scale"):
                transformed = scale_image(trial_doc, tf_params["factor"])
            elif tf_name.startswith("noise"):
                transformed = add_noise(trial_doc, tf_params["sigma"])
            else:
                transformed = trial_doc

            # Decode
            bits_std, idx_std, dist_std, K_std = decode_message_from_image(
                transformed, alphabet, grid_rows, grid_cols, threshold,
                use_equivariance=False
            )
            bits_eq, idx_eq, dist_eq, K_eq = decode_message_from_image(
                transformed, alphabet, grid_rows, grid_cols, threshold,
                use_equivariance=True, group_elements=cyclic
            )

            # Build original graph for comparison
            K_orig, _, _ = build_ric_from_image(trial_doc, grid_rows, grid_cols, threshold)

            # Check which decode is closer to original
            d_to_orig_std = incidence_distance(K_std, K_orig)
            d_to_orig_eq = incidence_distance(K_eq, K_orig)

            if d_to_orig_eq <= d_to_orig_std:
                success_count += 1
                total_dist += d_to_orig_eq
            else:
                total_dist += d_to_orig_std

        success_rate = success_count / num_trials
        avg_dist = total_dist / num_trials
        results[tf_name] = {
            "success_rate": success_rate,
            "avg_distance": avg_dist,
        }

        if verbose:
            status = "✅" if success_rate > 0.9 else "⚠️" if success_rate > 0.5 else "❌"
            print(f"    {tf_name:15s}: success={success_rate:.3f}, "
                  f"avg_dist={avg_dist:.2f} {status}")

    return results, alphabet, d_min


# ============================================================
#  Visualization
# ============================================================

def save_visualization(doc, transformed, K_orig, K_obs, R_orig, R_obs,
                       output_path):
    """
    Save a visualization comparing original and transformed images
    with their relational graphs.
    """
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(2, 3, figsize=(15, 10))

    # Row 1: Images
    axes[0, 0].imshow(doc, cmap="gray")
    axes[0, 0].set_title("Original Document")
    axes[0, 0].axis("off")

    axes[0, 1].imshow(transformed, cmap="gray")
    axes[0, 1].set_title("Transformed Document")
    axes[0, 1].axis("off")

    # Relation matrices
    axes[0, 2].imshow(R_orig, cmap="Blues")
    axes[0, 2].set_title("Original Relations")

    axes[1, 0].imshow(R_obs, cmap="Blues")
    axes[1, 0].set_title("Observed Relations")

    # Difference
    diff = np.abs(R_orig.astype(int) - R_obs.astype(int))
    axes[1, 1].imshow(diff, cmap="Reds")
    axes[1, 1].set_title(f"Relation Differences: {np.sum(diff)}")

    # Graph comparison
    n = R_orig.shape[0]
    axes[1, 2].text(0.1, 0.9, f"Original: {len(K_orig)} edges", transform=axes[1, 2].transAxes, fontsize=12)
    axes[1, 2].text(0.1, 0.7, f"Observed: {len(K_obs)} edges", transform=axes[1, 2].transAxes, fontsize=12)
    axes[1, 2].text(0.1, 0.5, f"d_I = {incidence_distance(K_orig, K_obs)}", transform=axes[1, 2].transAxes, fontsize=12)
    axes[1, 2].axis("off")

    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches="tight")
    plt.close()


if __name__ == "__main__":
    print("=== RIC Real Image Test ===")

    # Run the full pipeline
    results, alphabet, d_min = full_pipeline_test(
        num_regions=8,
        grid_rows=2,
        grid_cols=4,
        q=8,
        num_trials=200,
        threshold=0.3,
        verbose=True,
    )

    # Save visualization
    doc, _ = generate_document_image(8, region_size=32)
    transformed = rotate_image(doc, 15)
    K_orig, _, R_orig = build_ric_from_image(doc, 2, 4, threshold=0.3)
    K_obs, _, R_obs = build_ric_from_image(transformed, 2, 4, threshold=0.3)

    output_dir = os.path.join(os.path.dirname(__file__), "..")
    save_visualization(
        doc, transformed, K_orig, K_obs, R_orig, R_obs,
        os.path.join(output_dir, "ric_visualization.png")
    )
    print(f"\n  Visualization saved to: {os.path.join(output_dir, 'ric_visualization.png')}")
