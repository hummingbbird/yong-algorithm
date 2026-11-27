import sys
from collections import deque
input = sys.stdin.readline

dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]

N, M = map(int, input().split())
adj = []
for _ in range(N):
    adj.append(list(map(int, input().strip())))

def bfs(x, y):
    tovisit = deque([])
    tovisit.append((x, y))

    while tovisit:
        cx, cy = tovisit.popleft()

        for i in range(4):
            nx = cx + dx[i]
            ny = cy + dy[i]

            if 0 <= nx < N and 0 <= ny < M and adj[nx][ny] == 1:
                tovisit.append((nx, ny))
                adj[nx][ny] = adj[cx][cy] + 1
    return adj[N-1][M-1] # (N,M) 의 숫자가 최단 거리

print(bfs(0, 0))