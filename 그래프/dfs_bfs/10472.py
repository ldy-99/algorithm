# 백준 bfs + 상태전환(비트마스킹)

import sys
from collections import deque
input = sys.stdin.readline

dx = [0,0,0,1,-1]
dy = [0,1,-1,0,0]

# state는 (1,0,0,1,1,0,1,0,0) 와 같은 형태

def toggle(state:tuple ,y:int,x:int)-> tuple:
    '''상태 변환하는 함수'''
    arr = list(state)
    for d in range(5):
        ny = y + dy[d]
        nx = x + dx[d]
        
        if 0 <= nx < 3 and 0 <= ny < 3 :
            idx = nx * 3 + ny
            arr[idx] = 1 - arr[idx]
            
    return tuple(arr)

def bfs():
    start = (0,0,0,0,0,0,0,0,0)
    q = deque([start])
    
    # 시작:최소클릭
    visited = {start : 0}
    while q :
        state = q.popleft()
        for y in range(3):
            for x in range(3):
                nxt = toggle(state,y,x)
                if nxt not in visited :
                    visited[nxt] = visited[state] + 1
                    q.append(nxt)
    return visited

visited = bfs()
T = int(input())

for _ in range(T):
    target = []

    for _ in range(3):
        line = input().strip()

        for c in line:
            target.append(1 if c == '*' else 0)

    target = tuple(target)
    print(visited[target])