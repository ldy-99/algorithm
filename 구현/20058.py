# 백준 마법사 상어 시리즈(파이어스톰)
# bfs -> 평범 , 연결요소
# rotate -> 문제 정의에 맞게 회전
# melt -> 얼음을 바로 녹이면 안되는 이유 생각해보기. bfs에 영향을 주기 때문

import sys
from collections import deque
input = sys.stdin.readline

N,Q = map(int,input().split())
M = 2**N
board = [list(map(int,input().split())) for _ in range(M)]
level = list(map(int,input().split()))

dx = [1,-1,0,0]
dy = [0,0,1,-1]

def rotate(board:list[list[int]], L:int)->list[list[int]]:
    size = 2 ** L
    new = [[0] * M for _ in range(M)]
    
    for y in range(0,M,size):
        for x in range(0,M,size):
            for i in range(size):
                for j in range(size):
                    # new[1][3] = board[0][2]
                    new[y+j][x+size-1-i] = board[y+i][x+j]
    return new

def bfs(y:int, x:int)->int:
    q = deque([(y, x)])
    visited[y][x] = True
    cnt = 1

    while q:
        y, x = q.popleft()
        for d in range(4):
            ny = y + dy[d]
            nx = x + dx[d]

            if 0 <= ny < M and 0 <= nx < M:
                if not visited[ny][nx] and board[ny][nx] > 0:
                    visited[ny][nx] = True
                    q.append((ny, nx))
                    cnt += 1

    return cnt

def melt(board:list[list[int]])->None:
    coor = []
    for y in range(M):
        for x in range(M):
            # 얼음이 없음
            if board[y][x] == 0 :
                continue
            cnt = 0
            for d in range(4):
                ny = y + dy[d]
                nx = x + dx[d]
                if 0 <= nx < M and 0 <= ny < M :
                    if board[ny][nx] > 0 :
                        cnt += 1
            if cnt < 3 :
                coor.append((y,x))
    for y,x in coor :
        board[y][x] -= 1

for L in level:
    board = rotate(board,L)
    melt(board)

total = sum(map(sum,board))
visited = [[0] * M for _ in range(M)]
ans = 0

for y in range(M):
    for x in range(M):
        if board[y][x] > 0 and not visited[y][x] :
            ans = max(ans,bfs(y,x))
print(total)
print(ans)