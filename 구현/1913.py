# 백준 달팽이
# 가운데에서 시작 or (0,0) 에서 시작
# 방향전환 횟수보다 2번 반복 후 거리를 늘려주는게 핵심임

import sys
input = sys.stdin.readline

N=int(input())
M=int(input())

board = [[0] * N for _ in range(N)]
y,x = N//2 , N//2
board[x][y] = 1
move = ((-1,0) , (0,1) , (1,0) , (0,-1))

dist = 1
d = 0
num = 1

while num < N ** 2 :
    for _ in range(2):
        for _ in range(dist):
            x += move[d][0]
            y += move[d][1]
            num += 1
            board[x][y] = num
            if num == N**2 :
                break
        if num == N ** 2 :
            break
        d = (d+1) % 4
    dist += 1

for b in board:
    print(*b)

for i in range(N):
    for j in range(N):
        if board[i][j] == M:
            print(i+1,j+1)