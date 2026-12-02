# 백준 1461 (그리디)
import sys
input = sys.stdin.readline

N,M = map(int,input().split())
pos = list(map(int,input().split()))
answer = 0

# 양,음 구분
left = []
right = []

for p in pos :
    if p < 0 :
        left.append(-p)
    else:
        right.append(p)

left.sort(reverse=True)
right.sort(reverse=True)

max_dist = 0

# 좌,우 중에 제일 먼 거리를 찾음
if left:
    max_dist = max(max_dist,max(left))

if right :
    max_dist = max(max_dist , max(right))

for i in range(0,len(left),M) :
    answer += left[i] * 2
for i in range(0,len(right),M):
    answer += right[i] * 2

# 제일 먼 거리를 빼준다 (마지막에 방문할 거기 때문)
answer -= max_dist
print(answer)