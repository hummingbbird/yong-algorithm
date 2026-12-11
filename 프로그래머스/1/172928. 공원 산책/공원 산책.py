def solution(park, routes):
    x, y = 0, 0
    w, h = len(park[0]), len(park)
    # 1. 시작 좌표 찾기
    for i in range(h):
        for j in range(w):
            if park[i][j] == "S":
                x, y = i, j
    # 2. 이동 방향 결정
    ops = {"E": [0, 1], "W": [0, -1], "S":[1, 0], "N": [-1, 0]}
    for route in routes:
        op, n = route.split()
        dx, dy = ops[op]
        cx, cy = x, y
        isOk = True
        for i in range(int(n)):
            if cx + dx < 0 or cx + dx >= h or cy+dy < 0 or cy+dy >= w or park[cx+dx][cy+dy] == "X":
                isOk = False
                break
            else:
                cx += dx
                cy += dy
        if isOk:
            x, y = cx, cy
    return [x, y]