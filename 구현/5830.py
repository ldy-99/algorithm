# 백준 5830 (시뮬레이션)
import sys
input = sys.stdin.readline

# 회전 구현 - 상대 좌표 계산과 복원까지
# 회전 기준점을 (0,0) 으로 생각하기
def rotate(feet, pivot):
    px, py = feet[pivot]

    for foot in feet:
        x, y = feet[foot]
        x, y = x - px, y - py
        x, y = y, -x
        feet[foot] = (x + px, y + py)

feet = {
    "FL": (0, 1),
    "FR": (1, 1),
    "RL": (0, 0),
    "RR": (1, 0)
}

min_x, max_x = 0, 1
min_y, max_y = 0, 1

direction = 0

# 북0 , 동1 , 남2, 서3
dx = [0, 1, 0, -1]
dy = [1, 0, -1, 0]

moves = {'F': 0, 'R': 1, 'B': 2, 'L': 3}

N = int(input())

for _ in range(N):
    s = input().strip()
    foot = s[:2]
    cmd = s[-1]

    # 회전
    if cmd == 'P':
        direction = (direction + 1) % 4
        rotate(feet, foot)

    # 일반 이동
    else:
        # 현재 보고 있는 방향에 이동해야 할 방향을 더해준다
        d = (direction + moves[cmd]) % 4
        x, y = feet[foot]
        feet[foot] = (x + dx[d], y + dy[d])

    # 충돌 검사
    if len(set(feet.values())) < 4:
        print(-1)
        sys.exit()

    # 좌표 범위 갱신
    for x, y in feet.values():
        min_x = min(min_x, x)
        max_x = max(max_x, x)
        min_y = min(min_y, y)
        max_y = max(max_y, y)

answer = (max_x - min_x + 1) * (max_y - min_y + 1)
print(answer)