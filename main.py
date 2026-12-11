import os

def main():
    names = os.listdir("/input")
    name = names[0]
    stem = name[:-3] if name.endswith(".in") else name.rsplit(".", 1)[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        ans = 0
    else:
        # Build (weight, u, v) triples so a plain list sort orders by weight.
        edges = [(nums[i + 2], nums[i], nums[i + 1])
                 for i in range(2, 2 + 3 * m, 3)]
        edges.sort()
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            # find(u) with path halving, inlined
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            ru = u
            # find(v) with path halving, inlined
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            rv = v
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
