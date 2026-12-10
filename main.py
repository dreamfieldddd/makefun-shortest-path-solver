import os, heapq
f = os.listdir('/input')[0]
d = list(map(int, open('/input/' + f).read().split()))
N, M, Q = d[0], d[1], d[2]
adj = [[] for _ in range(N)]
i = 3
for _ in range(M):
    u, v, w = d[i], d[i+1], d[i+2]; i += 3
    adj[u].append((v, w))
qs = [None] * Q
for k in range(Q):
    qs[k] = (d[i], d[i+1]); i += 2
by_src = {}
for k, (s, t) in enumerate(qs):
    by_src.setdefault(s, []).append((k, t))
ans = [0] * Q
INF = 1 << 62
push = heapq.heappush
pop = heapq.heappop
for s, ql in by_src.items():
    tgt = {}
    for k, t in ql:
        if t == s:
            ans[k] = 0
        else:
            tgt.setdefault(t, []).append(k)
    if not tgt:
        continue
    dist = [INF] * N
    dist[s] = 0
    h = [(0, s)]
    left = len(tgt)
    tpop = tgt.pop
    while h and left:
        du, u = pop(h)
        if du != dist[u]:
            continue
        r = tpop(u, None)
        if r is not None:
            for k in r:
                ans[k] = du
            left -= 1
            if not left:
                break
        for v, w in adj[u]:
            nd = du + w
            if nd < dist[v]:
                dist[v] = nd
                push(h, (nd, v))
    for t, ks in tgt.items():
        for k in ks:
            ans[k] = -1
open('/output/' + f[:-2] + 'out', 'w').write('\n'.join(map(str, ans)) + '\n')
