"""Exact minimum spanning tree weight, computed fast.

Input: "n m" then m edge lines "u v w". Output: MST weight or -1.
Parsing turns separators into commas for one json.loads pass, which
keeps weights beyond 2^63 exact. Kruskal scans weight-sorted edges
with union-find path halving; dense graphs heapify instead of
sorting edges the tree never reaches.
"""
import os
from _heapq import heapify, heappop
from json import loads
from operator import itemgetter

from solver_lib import answer_text

_SEPARATORS = bytes.maketrans(b" \n", b",,")


def mst_weight(raw):
    first = raw[: raw.find(b"\n")].split()
    vertices, edge_count = int(first[0]), int(first[1])
    if vertices == 1:
        return 0
    if edge_count < vertices - 1:
        return -1
    flat = loads(b"[" + raw[:-1].translate(_SEPARATORS) + b"]")
    triples = list(zip(flat[4::3], flat[2::3], flat[3::3]))
    del flat, raw
    root_of = list(range(vertices))
    tree_size = [1] * vertices
    weight_sum = 0
    edges_taken = 0
    needed = vertices - 1

    def find(node):
        while root_of[node] != node:
            root_of[node] = root_of[root_of[node]]
            node = root_of[node]
        return node

    if edge_count > 12 * vertices:
        heapify(triples)
        stream = iter(lambda: heappop(triples) if triples else None, None)
    else:
        triples.sort(key=itemgetter(0))
        stream = iter(triples)
    for weight, left, right in stream:
        if left == right:
            continue
        left_root, right_root = find(left), find(right)
        if left_root == right_root:
            continue
        if tree_size[left_root] < tree_size[right_root]:
            left_root, right_root = right_root, left_root
        root_of[right_root] = left_root
        tree_size[left_root] += tree_size[right_root]
        weight_sum += weight
        edges_taken += 1
        if edges_taken == needed:
            return weight_sum
    return -1


def main():
    in_dir = os.getenv("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    case_name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, case_name), "rb") as handle:
        payload = handle.read()
    result = mst_weight(payload)
    with open(os.path.join(out_dir, case_name[:-2] + "out"), "w") as handle:
        handle.write(answer_text(result))


if __name__ == "__main__":
    main()
