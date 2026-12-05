# 우체국 (그리디)
# 공평하게
import sys
input = sys.stdin.readline

pos = []
total = 0
N = int(input())
for _ in range(N):
    X,A = map(int,input().split())
    total += A
    pos.append((X,A))

# 위치 기준 오름차순
acc = 0
pos.sort(key=lambda x : x[0])
# 왼쪽부터 누적 인구수 계산
for (x,a) in pos :
    acc += a
    if acc * 2 >= total :
        print(x)
        sys.exit(0)