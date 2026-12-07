# 백준 2138 
# XOR 상태변화 연습

import sys
input = sys.stdin.readline

N = int(input())
now = list(map(int, input().strip()))
target = list(map(int, input().strip()))

def solution(pressed):
    prev = 0
    cur = pressed
    cnt = pressed
    # i번 전구의 상태를 계산하려면 ?
    # now[i] ^ prev ^ cur ^ nxt
    
    for i in range(N - 1):
        # 현재 전구의 상태를 맞추기 위한 다음 스위치
        nxt = now[i] ^ target[i] ^ prev ^ cur
        cnt += nxt
        # 스위치 상태 이동
        prev = cur
        cur = nxt
    # 마지막 전구의 상태 확인
    if now[-1] ^ prev ^ cur == target[-1]:
        return cnt
    return float('inf')

ans = min(solution(0), solution(1))
print(ans if ans != float('inf') else -1)