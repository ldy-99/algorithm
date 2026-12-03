# 백준 2012번 (그리디)
# 예상 순위와 실제 순위의 차를 최소화 하는 문제
# [4,5,6,7] (정렬된 상태) 에서 그냥 앞에서부터 1,2,3,4 등 주면 된다.
import sys
input = sys.stdin.readline

N = int(input())
rank = []
for _ in range(N):
    rank.append(int(input()))
rank.sort()
nums = list(range(1,N+1))

result = [abs(a-b) for a,b in zip(rank,nums)]
print(sum(result))