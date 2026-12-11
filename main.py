# Fast exact MST solver (Kruskal) for make.fun's
# "Minimum Spanning Tree Blitz: Fastest Solver Wins".
#
# Reads the graph from /input/<id>.in (the only file in /input) and writes
# the total weight of a minimum spanning tree, or -1 when the graph is not
# connected, to /output/<id>.out. Standard library only, deterministic.
#
# Speed notes (this bounty is scored on CPU time):
#  - Parse with the C-level map(int, data.split()) over the whole file at
#    once; build the edge list with zip over strided slices (also C-level)
#    and let Timsort order (weight, u, v) tuples.
#  - Union-find with path halving and union by size, both finds inlined in
#    the hot loop; stop as soon as n-1 tree edges are taken.
#  - Weights are exact Python ints (up to 2**62 - 1 per edge, totals past
#    2**63), never floats, so no precision is ever lost.
#  - Loops (u == v) can never join a tree; they are skipped by the find
#    check for free (both ends share a root immediately).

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
        edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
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
        ans = total if taken == need else -1

    os.makedirs("/output", exist_ok=True)
    with open("/output/" + stem + ".out", "w") as f:
        f.write(str(ans))
        f.write("\n")


main()
