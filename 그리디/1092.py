# 백준 그리디
# 실제 물리적 삭제는 시간초과로 이어진다의 전형적인 예시임
# 2중 for문을 사용하여 박스를 전부 순회하면 시간초과

import sys
input = sys.stdin.readline

N = int(input())
crane = list(map(int,(input().split())))
M = int(input())
box = list(map(int,input().split()))

crane.sort(reverse=True)
box.sort(reverse=True)

if max(box) > max(crane) :
    print(-1)
    sys.exit(0)

visited = [0] * (len(box))
pos = [0] * N
time = 0
cnt = 0

# 핵심 로직 -> 직접 삭제 금지 , for 문으로 박스 순회 금지 , pos 활용
while cnt < M :
    for i in range(N) :
        while pos[i] < M :
            j = pos[i]
            pos[i] += 1
            if not visited[j] and crane[i] >= box[j]:
                visited[j] = 1
                cnt += 1
                break
    time += 1
print(time)