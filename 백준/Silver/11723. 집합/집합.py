import sys

input = sys.stdin.readline

M = int(input())
S = set()
for _ in range(M):
    line = input()

    if "all" in line:
        S = {int(i) for i in range(1, 21)}
    elif "empty" in line:
        S = set();

    else:
        cmd, num = line.split()
        num = int(num)
        if cmd == "add":
            S.add(num)
        elif cmd == "remove" and num in S:
            S.remove(num)
        elif cmd == "check":
            print(1 if num in S else 0)
        elif cmd == "toggle":
            if num in S:
                S.remove(num)
            else:
                S.add(num)