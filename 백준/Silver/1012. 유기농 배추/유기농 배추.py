import sys
from collections import deque
input = sys.stdin.readline

T = int(input())
for _ in range(T):
    queue = deque()
    m, n, k = map(int, input().split())
    # 1. m * n 짜리 2차원 배열 만들기
    field = [[0 for i in range(m)] for i in range(n)]
    for _ in range(k):
        x, y = map(int, input().split())
        field[y][x] = 1
        queue.append((y, x))
    
    # 2.
    ans = 0
    visited = [[False for i in range(m)] for i in range(n)] 
    dx = [-1, 1, 0, 0]
    dy = [0, 0 ,-1, 1]
    tovisit = deque()
    
    def bfs(cx, cy):
        visited[cx][cy] = True
        tovisit.append((cx, cy))
        
        while tovisit:
            x, y = tovisit.popleft()
            for i in range(4):
                nx, ny = x+dx[i], y+dy[i]
                if 0 <= nx and nx < n and 0 <=ny and ny < m:
                    if visited[nx][ny] == False and field[nx][ny] == 1:
                        visited[nx][ny] = True
                        tovisit.append((nx, ny))
        return 1
    
    for x, y in queue:
        if visited[x][y] == False:
            ans += bfs(x, y)
    print(ans)
        