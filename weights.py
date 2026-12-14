"""Estimate model weight storage without downloading any files."""
import argparse
import math


def estimate(parameters_b, bits, copies=1):
    """Return decimal GB for packed weights, excluding metadata and runtime."""
    if not math.isfinite(parameters_b) or parameters_b <= 0:
        raise ValueError("Parameter count must be positive and finite")
    if bits not in (2, 3, 4, 8, 16, 32) or copies < 1:
        raise ValueError("Unsupported precision or invalid number of copies")
    gb = parameters_b * (bits / 8) * copies
    if not math.isfinite(gb):
        raise ValueError("Result is too large")
    return gb


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("billions", type=float, help="Total parameters in billions")
    parser.add_argument("--bits", type=int, default=4, help="Bits per weight (default 4)")
    parser.add_argument("--copies", type=int, default=1, help="Number of full copies")
    args = parser.parse_args()
    try:
        gb = estimate(args.billions, args.bits, args.copies)
    except (ValueError, OverflowError) as exc:
        parser.error(str(exc))
    print(f"Packed weights: {gb:.2f} GB ({gb * (1e9 / 2**30):.2f} GiB)")


if __name__ == "__main__":
    main()
