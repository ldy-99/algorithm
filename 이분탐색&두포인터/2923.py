# 백준 2923 (두 포인터 , 그리디)
# 현재 코드는 python3 로 제출시 시간초과 pypy3는 통과
# 매 라운드시 정렬은 매칭에만 o(n^2) 이므로 시간초과

import sys
input = sys.stdin.readline

N = int(input())
A = [0] * 100
B = [0] * 100

for _ in range(N):
    a,b=map(int,input().split())
    A[a] += 1
    B[b] += 1

    tempA = A[:]
    tempB = B[:]
    
    # 서로 다른 끝 방향에서 시작 (그리디)
    
    left = 99
    right = 1
    ans = 0

    while left >= 1 and right <= 99:
        if tempA[left] == 0 :
            left -= 1
            continue
        if tempB[right] == 0 :
            right += 1
            continue
        # 한꺼번에 매칭시킬 수 있다면 cnt 만큼 차감
        cnt = min(tempA[left] , tempB[right])
        
        tempA[left] -= cnt
        tempB[right] -= cnt
        
        ans = max(ans , left + right)
    print(ans)