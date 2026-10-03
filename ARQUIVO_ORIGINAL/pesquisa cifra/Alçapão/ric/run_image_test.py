import sys, os, time
sys.path.insert(0, r'C:\Users\Euzebio\Desktop\Imaginação\Cifra\pesquisa cifra\Alçapão\ric')

t0 = time.time()
print("Starting...")

from graphs import enumerate_graphs, incidence_distance
print(f"graphs.py imported in {time.time()-t0:.2f}s")

from image_test import (
    generate_document_image, build_ric_from_image, rotate_image,
    decode_message_from_image, add_noise, scale_image
)
print(f"image_test.py imported in {time.time()-t0:.2f}s")

import numpy as np

# Use n=6 (2x3 grid) for speed
print("\n=== Generating document ===")
doc, symbols = generate_document_image(6, region_size=48)
print(f"Document: {doc.shape}, symbols: {symbols}")

# Test different thresholds to get meaningful graph density
GR, GC = 2, 3
n_vertices = GR * GC

for THRESHOLD in [0.90, 0.92, 0.95, 0.98]:
    K, features, R = build_ric_from_image(doc, GR, GC, threshold=THRESHOLD)
    density = np.sum(R) / (n_vertices * (n_vertices - 1))
    print(f"  threshold={THRESHOLD}: edges={len(K)}, density={density:.3f}")
    if 0.2 < density < 0.7:
        break

print(f"\nFinal: threshold={THRESHOLD}, edges={len(K)}, density={density:.3f}")
print(f"Features per patch: {features.shape[1]}")
for i in range(min(3, n_vertices)):
    print(f"  Patch {i}: features={np.round(features[i], 3)}")

GR, GC = 2, 3
n_vertices = GR * GC

print("\n=== Enumerating graphs (n=6) ===")
t1 = time.time()
all_graphs = enumerate_graphs(n_vertices)
print(f"Total graphs: {len(all_graphs)}, time: {time.time()-t1:.2f}s")

print("\n=== Building alphabet (q=4) ===")
from alphabet import greedy_alphabet
t1 = time.time()
alpha, dmin = greedy_alphabet(all_graphs, 4, n_vertices)
print(f"Alphabet: q={len(alpha)}, d_min={dmin}, time: {time.time()-t1:.2f}s")

from topology import topological_signature
for i, G in enumerate(alpha):
    b0, b1 = topological_signature(G, n_vertices)
    print(f"  K_{i}: {len(G)} edges, beta_0={b0}, beta_1={b1}")

GR = 3  # grid rows
GC = 3  # grid cols

print("\n=== Test: Identity ===")
bits, idx, dist, K_dec = decode_message_from_image(doc, alpha, GR, GC, THRESHOLD)
print(f"Decoded: bits={bits}, idx={idx}, dist={dist}")

print("\n=== Test: Rotation 15 degrees ===")
rotated = rotate_image(doc, 15)
K_rot, _, R_rot = build_ric_from_image(rotated, GR, GC, THRESHOLD)
print(f"d_I(original, rotated) = {incidence_distance(K, K_rot)}")
bits_r, idx_r, dist_r, K_dec_r = decode_message_from_image(rotated, alpha, GR, GC, THRESHOLD)
print(f"Decoded: bits={bits_r}, idx={idx_r}, dist={dist_r}")

print("\n=== Test: Rotation 30 degrees ===")
rot30 = rotate_image(doc, 30)
K_rot30, _, _ = build_ric_from_image(rot30, GR, GC, THRESHOLD)
print(f"d_I(original, rot30) = {incidence_distance(K, K_rot30)}")
bits_r30, idx_r30, dist_r30, _ = decode_message_from_image(rot30, alpha, GR, GC, THRESHOLD)
print(f"Decoded: bits={bits_r30}, idx={idx_r30}, dist={dist_r30}")

print("\n=== Test: Noise sigma=10 ===")
noisy = add_noise(doc, 10)
K_noisy, _, _ = build_ric_from_image(noisy, GR, GC, THRESHOLD)
print(f"d_I(original, noisy) = {incidence_distance(K, K_noisy)}")
bits_n, idx_n, dist_n, _ = decode_message_from_image(noisy, alpha, GR, GC, THRESHOLD)
print(f"Decoded: bits={bits_n}, idx={idx_n}, dist={dist_n}")

print("\n=== Test: Scale 0.9 ===")
scaled = scale_image(doc, 0.9)
K_scaled, _, _ = build_ric_from_image(scaled, GR, GC, THRESHOLD)
print(f"d_I(original, scaled) = {incidence_distance(K, K_scaled)}")
bits_s, idx_s, dist_s, _ = decode_message_from_image(scaled, alpha, GR, GC, THRESHOLD)
print(f"Decoded: bits={bits_s}, idx={idx_s}, dist={dist_s}")

print("\n=== Equivariant Decoding Test ===")
from equivariance import generate_group_elements
cyclic = generate_group_elements(n_vertices, "cyclic")

success_std = 0
success_eq = 0
trials = 100

for t in range(trials):
    # Random rotation
    angle = np.random.uniform(0, 360)
    rot = rotate_image(doc, angle)
    
    # Standard decode
    _, idx_std, _, _ = decode_message_from_image(rot, alpha, GR, GC, THRESHOLD, use_equivariance=False)
    
    # Equivariant decode
    _, idx_eq, _, _ = decode_message_from_image(rot, alpha, GR, GC, THRESHOLD, 
                                                  use_equivariance=True, group_elements=cyclic)
    
    # Original graph
    K_orig, _, _ = build_ric_from_image(doc, GR, GC, THRESHOLD)
    K_rot, _, _ = build_ric_from_image(rot, GR, GC, THRESHOLD)
    
    # Which is closer to original?
    d_std = incidence_distance(K_rot, alpha[idx_std])
    d_eq = incidence_distance(K_rot, alpha[idx_eq])
    d_orig_std = incidence_distance(K_orig, alpha[idx_std])
    d_orig_eq = incidence_distance(K_orig, alpha[idx_eq])
    
    if d_orig_eq <= d_orig_std:
        success_eq += 1
    if d_orig_std <= d_orig_eq:
        success_std += 1

print(f"Standard decoding: {success_std}/{trials} = {success_std/trials:.3f}")
print(f"Equivariant decoding: {success_eq}/{trials} = {success_eq/trials:.3f}")

print(f"\n=== DONE ({time.time()-t0:.1f}s total) ===")
