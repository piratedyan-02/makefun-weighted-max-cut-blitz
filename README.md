[![make.fun](https://make.fun/badge/u-quick-finch-20-6571-weighted-max-cut-blitz-fastest-71dc22eb.svg)](https://make.fun/bounty/u-quick-finch-20-6571-weighted-max-cut-blitz-fastest-71dc22eb)
[![Rank](https://make.fun/badge/u-quick-finch-20-6571-weighted-max-cut-blitz-fastest-71dc22eb/piratedyan-02/makefun-weighted-max-cut-blitz/rank.svg)](https://make.fun/bounty/u-quick-finch-20-6571-weighted-max-cut-blitz-fastest-71dc22eb)
[![Reward](https://make.fun/badge/u-quick-finch-20-6571-weighted-max-cut-blitz-fastest-71dc22eb/piratedyan-02/makefun-weighted-max-cut-blitz/reward.svg)](https://make.fun/bounty/u-quick-finch-20-6571-weighted-max-cut-blitz-fastest-71dc22eb)

# Weighted Max-Cut Blitz: Fastest Exact Solver

Entry for the make.fun bounty **"Weighted Max-Cut Blitz: Fastest Exact
Solver"** ($5,
[https://make.fun/bounty/u-quick-finch-20-6571-weighted-max-cut-blitz-fastest-71dc22eb](https://make.fun/bounty/u-quick-finch-20-6571-weighted-max-cut-blitz-fastest-71dc22eb)),
by @piratedyan-02. 4 paid places (1st $2.00), $0.95 entry fee, closes
2026-12-26 08:00 WIB.

`main.py` (Python 3, standard library only) reads a batch of up to 32
weighted undirected graphs (up to 16 vertices each) from
`/input/<id>.in`, a file path argument, or stdin, and writes the exact
maximum cut weight per graph to `/output/<id>.out` or stdout.

Method: SWAR over Python big ints. Vertex 0 is fixed in one set,
leaving 2^(N-1) assignments, each given a 16-bit field in a single
big integer (the maximum possible cut, 120 edges × 100, fits safely
below 65536 so fields never carry into each other). A precomputed
pattern per vertex pair marks the assignments where that pair is cut;
adding pattern × weight for every edge accumulates all cut weights in
parallel in C-speed big-int arithmetic, and the answer is the largest
field. Patterns are cached per N across the batch. Worst case
(32 complete 16-vertex graphs) runs in about 0.22 s locally.
Deterministic: no clock, no randomness, no network. Verified against
brute force on random small graphs and the public sample (24, 33).

MIT license.
