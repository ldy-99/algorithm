import sys
from collections import deque
input = sys.stdin.readline

dy = [0, -1, 1, 0, 0]
dx = [0, 0, 0, -1, 1]


# 각 위치를 클릭했을 때 반전되는 비트마스크 생성
def make_masks():
    masks = []

    for y in range(3):
        for x in range(3):
            mask = 0

            for d in range(5):
                ny = y + dy[d]
                nx = x + dx[d]

                if 0 <= ny < 3 and 0 <= nx < 3:
                    bit = 8 - (ny * 3 + nx)
                    mask |= (1 << bit)

            masks.append(mask)

    return masks


def bfs(masks):
    visited = [-1] * (1 << 9)

    # 모든 칸이 흰색인 초기 상태
    start = 0

    q = deque([start])
    visited[start] = 0

    while q:
        state = q.popleft()

        # 9개의 클릭 가능한 위치 탐색
        for mask in masks:
            nxt = state ^ mask

            if visited[nxt] == -1:
                visited[nxt] = visited[state] + 1
                q.append(nxt)

    return visited


masks = make_masks()
visited = bfs(masks)

T = int(input())

for _ in range(T):
    target = 0

    # 입력받은 보드를 정수로 변환
    for _ in range(3):
        line = input().strip()

        for c in line:
            target <<= 1

            if c == '*':
                target |= 1

    print(visited[target])

# 연산	역할
# 1 << bit	특정 비트 선택
# mask \|= (1 << bit)	특정 비트를 1로 설정
# state ^= mask	선택된 비트들을 동시에 반전
# target <<= 1	새로운 비트를 추가할 공간 확보
# 1 << 9	가능한 전체 상태의 개수