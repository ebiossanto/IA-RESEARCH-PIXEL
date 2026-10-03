"""
RIC - Characterization tests: what works, what doesn't, and limits.
"""

import sys, os, time
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))

from encoding_v3 import (
    build_alphabet, select_alphabet, encode_message, decode_image,
    assignment_to_image, full_test, THRESHOLD, GR, GC, N
)
from image_test import rotate_image, add_noise, scale_image
from graphs import incidence_distance


def test_noise_levels(alphabet, assignments_map, num_trials=50):
    """Test different noise levels."""
    print("\n--- Noise level sweep ---")
    bps = 2
    for sigma in [5, 10, 15, 20, 30, 40]:
        correct = 0
        total = 0
        for _ in range(num_trials):
            message = "".join(str(np.random.randint(0, 2)) for _ in range(bps * 2))
            assignments, symbols = encode_message(message, alphabet, assignments_map)
            for sym_idx, assign in zip(symbols, assignments):
                img = assignment_to_image(assign)
                img_n = add_noise(img, sigma)
                decoded, _, _ = decode_image(img_n, alphabet)
                correct += (decoded == sym_idx)
                total += 1
        rate = correct / max(total, 1)
        status = "OK" if rate > 0.9 else "MARGINAL" if rate > 0.5 else "FAIL"
        print(f"  sigma={sigma:2d}: {rate:.3f} [{status}]")


def test_scale_levels(alphabet, assignments_map, num_trials=50):
    """Test different scale factors."""
    print("\n--- Scale level sweep ---")
    bps = 2
    for scale in [0.8, 0.85, 0.9, 0.95, 1.0, 1.05, 1.1, 1.15, 1.2]:
        correct = 0
        total = 0
        for _ in range(num_trials):
            message = "".join(str(np.random.randint(0, 2)) for _ in range(bps * 2))
            assignments, symbols = encode_message(message, alphabet, assignments_map)
            for sym_idx, assign in zip(symbols, assignments):
                img = assignment_to_image(assign)
                if scale != 1.0:
                    img_s = scale_image(img, scale)
                else:
                    img_s = img
                decoded, _, _ = decode_image(img_s, alphabet)
                correct += (decoded == sym_idx)
                total += 1
        rate = correct / max(total, 1)
        status = "OK" if rate > 0.9 else "MARGINAL" if rate > 0.5 else "FAIL"
        print(f"  scale={scale:.2f}: {rate:.3f} [{status}]")


def test_rotation_levels(alphabet, assignments_map, num_trials=50):
    """Test different rotation angles."""
    print("\n--- Rotation level sweep ---")
    bps = 2
    for angle in [0, 5, 10, 15, 20, 30, 45, 90]:
        correct = 0
        total = 0
        for _ in range(num_trials):
            message = "".join(str(np.random.randint(0, 2)) for _ in range(bps * 2))
            assignments, symbols = encode_message(message, alphabet, assignments_map)
            for sym_idx, assign in zip(symbols, assignments):
                img = assignment_to_image(assign)
                if angle != 0:
                    img_r = rotate_image(img, angle)
                else:
                    img_r = img
                decoded, _, _ = decode_image(img_r, alphabet)
                correct += (decoded == sym_idx)
                total += 1
        rate = correct / max(total, 1)
        status = "OK" if rate > 0.9 else "MARGINAL" if rate > 0.5 else "FAIL"
        print(f"  angle={angle:2d}°: {rate:.3f} [{status}]")


def test_q_sizes(num_trials=50):
    """Test different alphabet sizes."""
    print("\n--- Alphabet size sweep ---")
    print("Building alphabet...")
    graph_map = build_alphabet(num_samples=3000, threshold=THRESHOLD)

    for q in [2, 4, 8]:
        alphabet, assignments_map, d_min = select_alphabet(graph_map, q=q)
        bps = int(np.log2(len(alphabet))) if len(alphabet) > 1 else 1

        # Test identity
        correct = 0
        total = 0
        for _ in range(num_trials):
            message = "".join(str(np.random.randint(0, 2)) for _ in range(bps * 2))
            assignments, symbols = encode_message(message, alphabet, assignments_map)
            for sym_idx, assign in zip(symbols, assignments):
                img = assignment_to_image(assign)
                decoded, _, _ = decode_image(img, alphabet)
                correct += (decoded == sym_idx)
                total += 1
        rate = correct / max(total, 1)
        print(f"  q={q}: d_min={d_min}, bps={bps}, identity_rate={rate:.3f}")


if __name__ == "__main__":
    t0 = time.time()
    print("=" * 60)
    print("  RIC Characterization Tests")
    print("=" * 60)

    # Build alphabet once
    print("\nBuilding alphabet (q=4)...")
    graph_map = build_alphabet(num_samples=3000, threshold=THRESHOLD)
    alphabet, assignments_map, d_min = select_alphabet(graph_map, q=4)
    print(f"  q={len(alphabet)}, d_min={d_min}")

    test_noise_levels(alphabet, assignments_map)
    test_scale_levels(alphabet, assignments_map)
    test_rotation_levels(alphabet, assignments_map)
    test_q_sizes()

    print(f"\n  Total time: {time.time()-t0:.1f}s")
