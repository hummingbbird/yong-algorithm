from collections import deque

def getMessage(action, name):
    if action == "Enter":
        return f"{name}님이 들어왔습니다.";
    if action == "Leave":
        return f"{name}님이 나갔습니다.";

def solution(record):
    answer = []
    queue = deque()
    dict = {}
    for r in record:
        lst = list(r.split())
        # 1. leave 인 경우
        if len(lst) == 2:
            queue.append((lst[0], lst[1]))
        elif lst[0] == "Enter":
            queue.append((lst[0], lst[1]))
            dict[lst[1]] = lst[2]
        else:
            dict[lst[1]] = lst[2]
            
    while queue:
        action, uid = queue.popleft()
        answer.append(getMessage(action, dict[uid]))
        
    return answer