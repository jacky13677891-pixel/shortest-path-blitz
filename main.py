import os
import sys
import heapq

def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    files = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    if not files:
        return
    in_path = os.path.join(in_dir, sorted(files)[0])
    case_id = os.path.splitext(os.path.basename(in_path))[0]
    with open(in_path, "rb") as f:
        data = list(map(int, f.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it); m = next(it); q = next(it)
    adj = [[] for _ in range(n)]
    for _ in range(m):
        try:
            u = next(it); v = next(it); w = next(it)
        except StopIteration:
            break
        if 0 <= u < n and 0 <= v < n:
            adj[u].append((v, w))
    queries = []
    for _ in range(q):
        try:
            s = next(it); t = next(it)
        except StopIteration:
            break
        queries.append((s, t))
    # group by source
    by_src = {}
    for idx, (s, t) in enumerate(queries):
        by_src.setdefault(s, []).append((idx, t))
    ans = [-1] * len(queries)
    INF = 10**30
    for s, lst in by_src.items():
        targets = set(t for _, t in lst)
        # s==t is 0
        dist = {s: 0}
        heap = [(0, s)]
        remaining = set(targets)
        remaining.discard(s)
        while heap and remaining:
            d, u = heapq.heappop(heap)
            if d != dist.get(u, INF):
                continue
            if u in remaining:
                remaining.discard(u)
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist.get(v, INF):
                    dist[v] = nd
                    heapq.heappush(heap, (nd, v))
        for idx, t in lst:
            ans[idx] = dist.get(t, -1) if t != s else 0
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + ".out"), "w", encoding="utf-8") as f:
        f.write("\n".join(str(x) for x in ans) + ("\n" if ans else ""))

if __name__ == "__main__":
    main()
