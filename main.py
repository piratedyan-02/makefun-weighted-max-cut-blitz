#!/usr/bin/env python3
"""Exact weighted max-cut for a batch of small graphs.

Entry for the make.fun bounty "Weighted Max-Cut Blitz: Fastest Exact
Solver" ($5,
https://make.fun/bounty/u-quick-finch-20-6571-weighted-max-cut-blitz-fastest-71dc22eb),
by @piratedyan-02. Python 3 standard library only, no network.

Input: T graphs, each "N M" followed by M lines "u v w" (N <= 16).
Output: one exact maximum cut weight per graph, one per line.
Reads /input/<id>.in files and writes /output/<id>.out when present,
else a file path argument, else stdin -> stdout.

Method (SWAR over Python big ints): vertex 0 is fixed in set A, leaving
2^(N-1) assignments. Every assignment gets a 16-bit field in one big
integer (max cut <= 120 edges * 100 = 12000 < 65536, so fields never
carry into each other). For each vertex pair (u, v) a precomputed
pattern integer has field 1 exactly where u and v lie on opposite
sides; adding pattern * w for every edge accumulates all cut weights
in parallel in C-speed big-int arithmetic. The answer is the largest
16-bit field. Patterns are cached per N across the batch.
Deterministic: no clock, no randomness.
"""
import os
import sys
from array import array

_CACHE = {}


def _pair_patterns(n):
    """(patterns, field_count): patterns[(u, v)] has 16-bit field 1
    for each assignment (vertices 1..n-1 varying, vertex 0 fixed)
    where u and v are on opposite sides, else 0."""
    cnt = 1 << (n - 1)
    vertex = [0] * n
    for v in range(1, n):
        block = 1 << (v - 1)
        unit = b"\x01\x00" * block
        zero = b"\x00\x00" * block
        vertex[v] = int.from_bytes((zero + unit) * (cnt // (2 * block)),
                                   "little")
    patterns = {}
    for u in range(n):
        pu = vertex[u]
        for v in range(u + 1, n):
            patterns[(u, v)] = pu ^ vertex[v]
    return patterns, cnt


def max_cut(n, edges):
    if n < 2 or not edges:
        return 0
    cached = _CACHE.get(n)
    if cached is None:
        cached = _pair_patterns(n)
        _CACHE[n] = cached
    patterns, cnt = cached
    total = 0
    for u, v, w in edges:
        if u > v:
            u, v = v, u
        total += patterns[(u, v)] * w
    fields = array("H")
    fields.frombytes(total.to_bytes(cnt * 2, "little"))
    return max(fields)


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 0
    t = nums[pos]
    pos += 1
    out = []
    for _ in range(t):
        n, m = nums[pos], nums[pos + 1]
        pos += 2
        edges = []
        for _ in range(m):
            edges.append((nums[pos], nums[pos + 1], nums[pos + 2]))
            pos += 3
        out.append(str(max_cut(n, edges)))
    return "\n".join(out) + "\n"


def main():
    if os.path.isdir("/input"):
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
        if names:
            os.makedirs("/output", exist_ok=True)
            for name in names:
                with open(os.path.join("/input", name), "rb") as fh:
                    result = solve(fh.read())
                with open(os.path.join("/output", name[:-3] + ".out"),
                          "w") as fh:
                    fh.write(result)
            return
    if len(sys.argv) > 1:
        with open(sys.argv[1], "rb") as fh:
            sys.stdout.write(solve(fh.read()))
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
