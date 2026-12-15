"""Minimum Spanning Tree Blitz: exact MST total weight, fast.

Reads the only file in $MAKEFUN_INPUT_DIR (else /input): first line
"n m", then m lines "u v w" (0-based endpoints, 0 <= w < 2^62).
Writes one line to the matching .out file in $MAKEFUN_OUTPUT_DIR
(else /output): the exact MST total weight, or -1 if disconnected.

Speed choices (stdlib only):
- The input format is guaranteed plain decimal separated by single
  spaces and LFs, so the whole file parses in one C pass by turning
  separators into commas and handing it to json.loads, which keeps
  big integers exact (weights and totals pass 2^63).
- Kruskal with edges sorted by weight only (key=itemgetter(0)), so
  equal weights never pay for tuple comparisons; union-find with
  path halving and union by size, inlined in the scan loop, stopping
  as soon as the tree is complete.
- When edges vastly outnumber vertices (dense graphs), heapify +
  heappop avoids sorting edges the tree never reaches.
"""
import os
from _heapq import heapify, heappop
from json import loads
from operator import itemgetter

from solver_lib import answer_text

_SEP = bytes.maketrans(b" \n", b",,")


def solve(data):
    head = data[: data.find(b"\n")].split()
    n, m = int(head[0]), int(head[1])
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    nums = loads(b"[" + data[:-1].translate(_SEP) + b"]")
    edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
    del nums, data
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    target = n - 1
    if m > 10 * n:
        heapify(edges)
        while edges:
            w, u, v = heappop(edges)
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
                if taken == target:
                    return total
        return -1
    edges.sort(key=itemgetter(0))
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
            if taken == target:
                return total
    return -1


def main():
    inp = os.getenv("MAKEFUN_INPUT_DIR", "/input")
    out = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(inp)[0]
    with open(os.path.join(inp, name), "rb") as f:
        data = f.read()
    answer = solve(data)
    with open(os.path.join(out, name[:-2] + "out"), "w") as f:
        f.write(answer_text(answer))


if __name__ == "__main__":
    main()
