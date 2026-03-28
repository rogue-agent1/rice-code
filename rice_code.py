#!/usr/bin/env python3
"""rice_code - Rice/Golomb-Rice coding for integers."""
import argparse, math

def rice_encode(n: int, k: int) -> str:
    if n < 0: raise ValueError("Non-negative integers only")
    m = 1 << k
    q, r = divmod(n, m)
    unary = "1" * q + "0"
    binary = format(r, f"0{k}b") if k > 0 else ""
    return unary + binary

def rice_decode(bits: str, k: int) -> tuple:
    q = 0
    i = 0
    while i < len(bits) and bits[i] == "1":
        q += 1; i += 1
    i += 1  # skip 0
    m = 1 << k
    r = int(bits[i:i+k], 2) if k > 0 else 0
    return q * m + r, i + k

def optimal_k(values: list) -> int:
    if not values: return 0
    mean = sum(values) / len(values)
    if mean <= 0: return 0
    return max(0, int(round(math.log2(mean))))

def main():
    p = argparse.ArgumentParser(description="Rice coding")
    p.add_argument("cmd", choices=["encode", "decode", "optimal"])
    p.add_argument("values", nargs="+", type=int)
    p.add_argument("-k", type=int, default=None)
    args = p.parse_args()
    if args.cmd == "optimal":
        k = optimal_k(args.values)
        total = sum(len(rice_encode(v, k)) for v in args.values)
        print(f"Optimal k={k}, total bits={total}")
    elif args.cmd == "encode":
        k = args.k if args.k is not None else optimal_k(args.values)
        for v in args.values:
            code = rice_encode(v, k)
            print(f"{v} -> {code} (k={k}, {len(code)} bits)")
    else:
        k = args.k or 2
        bits = str(args.values[0])
        val, consumed = rice_decode(bits, k)
        print(f"{bits} -> {val} (k={k})")

if __name__ == "__main__":
    main()
