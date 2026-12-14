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


def positive(value):
    number = float(value)
    if not math.isfinite(number) or number <= 0:
        raise argparse.ArgumentTypeError("Expected a finite positive number")
    return number


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("billions", nargs="?", type=positive, help="Total parameters in billions")
    source.add_argument("--size-gb", type=positive, help="Known download size in decimal GB")
    parser.add_argument("--bits", type=int, help="Bits per weight (default 4)")
    parser.add_argument("--copies", type=int, default=1, help="Number of full copies")
    parser.add_argument("--mbps", type=positive, help="Link speed in megabits per second")
    parser.add_argument("--free-gb", type=positive, help="Available disk space in decimal GB")
    args = parser.parse_args(argv)
    if args.copies < 1:
        parser.error("--copies must be at least 1")
    if args.size_gb is not None and args.bits is not None:
        parser.error("--bits cannot be used with --size-gb")
    try:
        single = args.size_gb
        if single is None:
            single = estimate(args.billions, 4 if args.bits is None else args.bits)
        gb = single * args.copies
        if not math.isfinite(gb):
            raise ValueError("Result is too large")
        if args.mbps:
            seconds = math.ceil(single * 8000 / args.mbps)
    except (ValueError, OverflowError) as exc:
        parser.error(str(exc))
    label = "Storage" if args.size_gb else "Packed weights"
    print(f"{label}: {gb:.2f} GB ({gb * (1e9 / 2**30):.2f} GiB)")
    if args.free_gb:
        delta = args.free_gb - gb
        print(f"{'Remaining' if delta >= 0 else 'Shortfall'}: {abs(delta):.2f} GB")
    if args.mbps:
        hours, rest = divmod(seconds, 3600)
        print(f"Ideal download (one copy): {hours:02d}:{rest // 60:02d}:{rest % 60:02d}")


if __name__ == "__main__":
    main()
