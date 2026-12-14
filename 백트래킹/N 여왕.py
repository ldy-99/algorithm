# N 여왕과 대각선 음수 인덱스의 이해
# 인덱스를 신경 쓰지 않고 싶다 -> 집합으로 관리(시간 약갼 더 소모됨)
# 리스트로 관리할 경우 r-c 가 음수 인덱스가 될 경우 문제가 생김
# 양수 인덱스로 관리하기 위해 r-c+N 을 사용함
import sys
input = sys.stdin.readline

def solution(n: int) -> int:
    cols = set()
    diag1 = set()
    diag2 = set()
    count = 0

    def dfs(r: int) -> None:
        nonlocal count
        if r == n:
            count += 1
            return

        for c in range(n):
            if c in cols or (r + c) in diag1 or (r - c) in diag2:
                continue

            cols.add(c)
            diag1.add(r + c)
            diag2.add(r - c)
            dfs(r + 1)
            cols.remove(c)
            diag1.remove(r + c)
            diag2.remove(r - c)
    dfs(0)
    return count
n=int(input())
print(solution(n))