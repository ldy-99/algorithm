# 백준 2785 (그리디)
# 시뮬레이션에 집중할 필요 없음

import sys
input = sys.stdin.readline

N = int(input())
chain = list(map(int, input().split()))
chain.sort()

remain = N
idx = 0
ans = 0

while remain > 1:
    chain[idx] -= 1
    ans += 1
    remain -= 1

    # 체인이 하나만 남았다면 연결 완료
    if remain == 1:
        break

    # 연결 재료로 사용한 체인이 완전히 소모된 경우
    if chain[idx] == 0:
        remain -= 1
        idx += 1
print(ans)