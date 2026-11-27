from collections import deque

N, M, V = map(int, input().split())
adj = [[] for _ in range(N + 1)]
ans_dfs = []  # dfs 결과를 저장할 리스트
ans_bfs = []  # bfs 결과를 저장할 리스트

for _ in range(M):
    start, end = map(int, input().split())
    adj[start].append(end)
    adj[end].append(start)

for i in range(1, N + 1):
    adj[i].sort()

dfs_v = [0] * (N + 1)


def dfs(c):
    ans_dfs.append(c)
    dfs_v[c] = 1

    for n in adj[c]:
        if dfs_v[n] == 0:
            dfs(n)

bfs_v = [0] * (N + 1)
tovisit = deque()

def bfs(s):
    tovisit.append(s)
    bfs_v[s] = 1

    while tovisit:
        u = tovisit.popleft()
        ans_bfs.append(u)

        for v in adj[u]:
            if bfs_v[v] == 0:
                bfs_v[v] = 1
                tovisit.append(v)

dfs(V)
bfs(V)

print(' '.join(map(str, ans_dfs)))
print(' '.join(map(str, ans_bfs)))