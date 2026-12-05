# 1082번 dp 풀이
# 무한배낭과 유사

import sys
input = sys.stdin.readline

N = int(input())
P = list(map(int,input().split()))
M = int(input())

# dp[m] = m원 이하로 만들 수 있는 가장 큰 방 번호

dp = [0] * (M+1)
for i in range(M+1):
    for j in range(N):
        # 숫자가격 P[j] 일 때 기존 방번호 * 10 + 새로운 숫자
        if i < P[j] :
            continue
        dp[i] = max(dp[i] , dp[i - P[j]] * 10 + j)
print(dp[M])