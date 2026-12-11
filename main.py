# Fast exact MST solver (Kruskal) for make.fun's
# "Minimum Spanning Tree Blitz: Fastest Solver Wins".
#
# Reads the graph from /input/<id>.in (the only file in /input) and writes
# the total weight of a minimum spanning tree, or -1 when the graph is not
# connected, to /output/<id>.out. Standard library only, deterministic.
#
# Speed notes (this bounty is scored on CPU time):
#  - Parse with the C-level map(int, data.split()) over the whole file at
#    once; order the edges by weight with sorted(range(m), key=ws.__getitem__)
#    (a C-level key, no per-edge tuple built) and index the three strided
#    columns in the union-find loop.
#  - Union-find with path halving and union by size, both finds inlined in
#    the hot loop; stop as soon as n-1 tree edges are taken.
#  - Weights are exact Python ints (up to 2**62 - 1 per edge, totals past
#    2**63), never floats, so no precision is ever lost.
#  - Loops (u == v) can never join a tree; the find check rejects them for
#    free (both ends share a root immediately).

import os


def main():
    names = os.listdir("/input")
    name = names[0]
    stem = name[:-3] if name.endswith(".in") else name

    with open("/input/" + name, "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    if n == 1:
        ans = 0
    elif m == 0:
        ans = -1
    else:
        us = nums[2::3]
        vs = nums[3::3]
        ws = nums[4::3]
        order = sorted(range(m), key=ws.__getitem__)
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for i in order:
            u = us[i]
            v = vs[i]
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
                total += ws[i]
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1

    os.makedirs("/output", exist_ok=True)
    with open("/output/" + stem + ".out", "w") as f:
        f.write(str(ans))
        f.write("\n")


main()
