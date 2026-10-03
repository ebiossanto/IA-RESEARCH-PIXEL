"""
RIC - Channel simulation: encoding, noisy channel, and decoding.

Simulates the RIC communication pipeline:
  1. Encode: message -> symbol (graph from alphabet)
  2. Transmit: add relational noise (flip edges)
  3. Decode: nearest symbol in alphabet
  4. Measure: BER, symbol error rate, success rate
"""

import random
import math
from graphs import incidence_distance, vector_to_graph, edge_vector, enumerate_graphs
from alphabet import compute_d_min, compute_distance_matrix


def encode(message, alphabet, bits_per_symbol=None):
    """
    Encode a binary message into a sequence of symbols from the alphabet.

    Each symbol maps to floor(log2(q)) bits.
    """
    q = len(alphabet)
    if bits_per_symbol is None:
        bits_per_symbol = int(math.log2(q)) if q > 1 else 1

    symbols = []
    for i in range(0, len(message), bits_per_symbol):
        chunk = message[i : i + bits_per_symbol]
        # Pad if needed
        while len(chunk) < bits_per_symbol:
            chunk = chunk + "0"
        idx = int(chunk, 2)
        idx = idx % q  # Wrap around
        symbols.append(idx)

    return symbols


def decode(symbols_received, alphabet, all_edges):
    """
    Decode received symbols using minimum incidence distance.

    For each received graph, find the closest symbol in the alphabet.
    """
    decoded = []
    for K_obs in symbols_received:
        best_idx = -1
        best_dist = float("inf")
        for idx, K_ref in enumerate(alphabet):
            d = incidence_distance(K_obs, K_ref)
            if d < best_dist:
                best_dist = d
                best_idx = idx
        decoded.append(best_idx)
    return decoded


def add_relational_noise(K, num_errors, all_edges):
    """
    Simulate relational noise by flipping random edges.

    With probability p, each edge is:
      - added if absent
      - removed if present
      - swapped (if two edges are selected)

    Returns the corrupted graph and number of actual flips.
    """
    edge_list = list(all_edges)
    K_edges = set(K)
    num_edges = len(all_edges)

    # Choose random edges to flip
    edges_to_flip = random.sample(range(num_edges), min(num_errors, num_edges))

    actual_flips = 0
    for e_idx in edges_to_flip:
        edge = edge_list[e_idx]
        if edge in K_edges:
            K_edges.remove(edge)
        else:
            K_edges.add(edge)
        actual_flips += 1

    return frozenset(K_edges), actual_flips


def simulate_channel(alphabet, n, num_trials=1000, error_rates=None,
                     all_graphs=None, verbose=False):
    """
    Simulate the RIC channel with varying error rates.

    Returns a list of (error_rate, success_rate, avg_bit_errors) tuples.
    """
    if error_rates is None:
        error_rates = [0, 1, 2, 3, 4, 5, 6, 7, 8]

    if all_graphs is None:
        all_graphs = enumerate_graphs(n)

    # Build edge list
    from itertools import combinations
    all_edges = [frozenset({i, j}) for i, j in combinations(range(n), 2)]
    max_edges = len(all_edges)

    q = len(alphabet)
    bits_per_symbol = int(math.log2(q)) if q > 1 else 1

    # Distance matrix
    dist_matrix = compute_distance_matrix(alphabet)
    d_min = compute_d_min(alphabet)
    t_capability = (d_min - 1) // 2

    if verbose:
        print(f"\n  Channel simulation: q={q}, d_min={d_min}, t={t_capability}")
        print(f"  {num_trials} trials per error level\n")

    results = []

    for num_errors in error_rates:
        success_count = 0
        total_bit_errors = 0
        total_correctable = 0

        for trial in range(num_trials):
            # Random message
            msg_bits = random.getrandbits(bits_per_symbol)
            msg_bin = format(msg_bits, f"0{bits_per_symbol}b")
            symbol_idx = msg_bits % q

            # Original graph
            K_original = alphabet[symbol_idx]

            # Add noise
            K_noisy, actual_flips = add_relational_noise(K_original, num_errors, all_edges)

            # Decode
            decoded_idx = min(
                range(q),
                key=lambda i: incidence_distance(K_noisy, alphabet[i])
            )

            # Check
            if decoded_idx == symbol_idx:
                success_count += 1

            # Count bit errors between original and decoded
            orig_bin = format(symbol_idx, f"0{bits_per_symbol}b")
            dec_bin = format(decoded_idx, f"0{bits_per_symbol}b")
            bit_errors = sum(a != b for a, b in zip(orig_bin, dec_bin))
            total_bit_errors += bit_errors

            # Check if error is within correction capability
            d_to_nearest = min(
                incidence_distance(K_noisy, alphabet[i])
                for i in range(q)
            )
            if d_to_nearest <= t_capability:
                total_correctable += 1

        success_rate = success_count / num_trials
        avg_bit_errors = total_bit_errors / num_trials
        correctable_rate = total_correctable / num_trials

        results.append({
            "num_errors": num_errors,
            "success_rate": success_rate,
            "avg_bit_errors": avg_bit_errors,
            "correctable_rate": correctable_rate,
        })

        if verbose:
            print(
                f"  Errors={num_errors:2d}: "
                f"success={success_rate:.3f}, "
                f"avg_bits_err={avg_bit_errors:.3f}, "
                f"correctable={correctable_rate:.3f}"
            )

    return results


def bits_per_use(alphabet, n):
    """
    Compute the effective bits per channel use.
    """
    q = len(alphabet)
    return math.log2(q) if q > 1 else 0


def capacity_analysis(alphabet, n):
    """
    Analyze the capacity of the RIC channel.
    """
    d_min = compute_d_min(alphabet)
    t = (d_min - 1) // 2
    bpu = bits_per_use(alphabet, n)

    print(f"\n  === Capacity Analysis ===")
    print(f"  Alphabet size q: {len(alphabet)}")
    print(f"  Bits per symbol: {bpu:.2f}")
    print(f"  d_min: {d_min}")
    print(f"  Error correction t: {t}")
    print(f"  Max correctable errors per symbol: {t}")
    print(f"  Redundancy: {1 - bpu / len(all_edges_raw(n)):.2f}")

    return {
        "q": len(alphabet),
        "bits_per_symbol": bpu,
        "d_min": d_min,
        "error_correction": t,
    }


def all_edges_raw(n):
    """Helper: number of possible edges."""
    from itertools import combinations
    return len(list(combinations(range(n), 2)))


if __name__ == "__main__":
    from graphs import enumerate_graphs
    from alphabet import greedy_alphabet

    print("=== Channel Simulation Demo (n=4) ===")
    graphs = enumerate_graphs(4)

    # Build a small alphabet
    alpha, dmin = greedy_alphabet(graphs, q=4, n=4)
    print(f"Alphabet: q={len(alpha)}, d_min={dmin}")

    # Simulate
    results = simulate_channel(alpha, n=4, num_trials=500, verbose=True)
