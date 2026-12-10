"""Minimum spanning tree solver.

Reads one undirected weighted graph and writes the exact total weight of
its minimum spanning tree, or -1 when the graph is not connected.

Grading channel (per the kit's RULES.txt): the graph is read from
/input/<id>.in (the only file in /input) and the answer is written to
/output/<id>.out. Standard input/output are not used by the grader; a
stdin/stdout fallback is kept only for local testing.

Algorithm: Kruskal with union-find (path halving + union by size).
Edges are sorted by weight with Timsort; the parse uses C-speed
map(int, data.split()) and builds the (weight, u, v) triples with zip
over slices, so the Python-level work per edge stays minimal. Two cheap
early exits avoid parsing/sorting work entirely: a single vertex is
always 0, and fewer than n-1 edges can never connect n vertices.
Weights are exact Python ints (up to 2**62 - 1, totals past 2**63),
never floats, so no precision is lost.
"""

import os
import sys


def mst_total(data):
    """Return the exact MST total for the graph in `data` (bytes), or -1."""
    nl = data.find(b"\n")
    head = data if nl < 0 else data[:nl]
    first, _, second = head.partition(b" ")
    n = int(first)
    m = int(second)
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    # Flat ints: n, m, u0, v0, w0, u1, v1, w1, ...
    nums = list(map(int, data.split()))
    # Triples as (weight, u, v) so a plain sort orders by weight.
    edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        if u == v:
            continue
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    # The grader mounts the case at /input and collects /output; on the
    # process driver those mounts are host directories named by env vars
    # (MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR), so read the env first and
    # fall back to the container paths. A fixed absolute path would read
    # a stale directory on the process driver and write where the grader
    # never collects.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = []
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    names = [nm for nm in names if nm.endswith(".in")] or names
    if names:
        in_name = sorted(names)[0]
        with open(os.path.join(in_dir, in_name), "rb") as fh:
            data = fh.read()
        answer = mst_total(data)
        stem = in_name[:-3] if in_name.endswith(".in") else in_name
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, stem + ".out"), "wb") as fh:
            fh.write(str(answer).encode("ascii") + b"\n")
    else:
        # Local-testing fallback only; the grader uses the file channel.
        data = sys.stdin.buffer.read()
        sys.stdout.write(str(mst_total(data)) + "\n")


if __name__ == "__main__":
    main()
