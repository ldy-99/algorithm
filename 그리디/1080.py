import sys
input = sys.stdin.readline

N,M = map(int,input().split())
A= [list(map(int,input().strip())) for _ in range(N)]
B = [list(map(int,input().strip())) for _ in range(N)]
cnt = 0

def toggle(y,x):
    for dy in range(3):
        for dx in range(3):
            A[y+dy][x+dx] ^= 1

# 왼쪽 위 부터 바꾸고 확정된 부분은 더 이상 건드리지 않는 것이 그리디임
for y in range(N-2):
    for x in range(M-2):
        if A[y][x] != B[y][x] :
            toggle(y,x)
            cnt += 1
if A == B :
    print(cnt)
else:
    print(-1)