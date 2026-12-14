# 백준 구현문제
# 각 기능별 함수 구현
# 재방문이 가능한 것이 핵심 (first visit 사용)
import sys
input = sys.stdin.readline

# 물고기 방향
fdy = [0, -1, -1, -1, 0, 1, 1, 1]
fdx = [-1, -1, 0, 1, 1, 1, 0, -1]
# 상어 방향
sdy = [-1, 0, 1, 0]
sdx = [0, -1, 0, 1]

def copy_fish(board:list[list[list]]):
    copied = [[board[y][x][:] for x in range(4)] for y in range(4)]
    return copied

def move_fish(board: list[list[list]],smell:list[list[int]],sy:int,sx:int):
    new = [[[] for _ in range(4)] for _ in range(4)]
    for y in range(4):
        for x in range(4):
            for d in board[y][x]:
                
                for i in range(8):
                    nd = (d-i) % 8
                    
                    ny = y + fdy[nd]
                    nx = x + fdx[nd]
                    
                    if 0 <= nx < 4 and 0 <= ny < 4 :
                        if (nx,ny) != (sx,sy) and smell[ny][nx] == 0 :
                            new[ny][nx].append(nd)
                            break
                else:
                    # 이동 불가능
                    new[y][x].append(d)
    return new

def shark_path(board: list[list[list]],sy:int,sx:int):
    mx_cnt = -1
    best = []
    visited = set()
    def dfs(y:int, x:int ,depth:int , cnt:int ,path:list[int]):
        nonlocal mx_cnt , best
        if depth == 3 :
            # 최대 물고기 수 비교
            if cnt > mx_cnt:
                mx_cnt = cnt
                best = path[:]
            return
        for d in range(4):
            nx = x + sdx[d]
            ny = y + sdy[d]
            first_visit = (ny,nx) not in visited
            if 0 <= nx < 4 and 0 <= ny < 4 :
                if first_visit :
                    fish = len(board[ny][nx])
                    visited.add((ny, nx))
                else:
                    fish = 0
                
                path.append(d)
                dfs(ny, nx, depth + 1, cnt + fish, path)
                path.pop()
                
                if first_visit:
                    visited.remove((ny,nx))
    dfs(sy, sx, 0, 0, [])
    return best

def move_shark(board:list[list[list]], smell:list[list[int]] ,sy:int ,sx:int ,path:list[int]):
    '''최적의 경로를 통해서 이동'''
    for d in path :
        sy += sdy[d]
        sx += sdx[d]
        if board[sy][sx]:
            board[sy][sx].clear()
            # 냄새는 2턴동안 지속되지만 생성된 턴에 즉시 1이 감소하기 때문이다
            smell[sy][sx] = 3
    return sy,sx

def remove_smell(smell:list[list[int]])->None:
    for y in range(4):
        for x in range(4):
            if smell[y][x] > 0 :
                smell[y][x] -= 1

def duplicate_fish(board:list[list[list]] , copied:list[list[list]])->None:
    for y in range(4):
        for x in range(4):
            board[y][x].extend(copied[y][x])

M, S = map(int, input().split())
board = [[[] for _ in range(4)] for _ in range(4)]
smell = [[0] * 4 for _ in range(4)]

for _ in range(M):
    y, x, d = map(int, input().split())
    board[y-1][x-1].append(d-1)

# 상어 위치 저장
sy, sx = map(int, input().split())
sy -= 1
sx -= 1
for _ in range(S):
    copied = copy_fish(board)
    board = move_fish(board,smell,sy,sx)
    path = shark_path(board,sy,sx)
    sy,sx = move_shark(board,smell,sy,sx,path)
    remove_smell(smell)
    duplicate_fish(board,copied)
total = 0
for i in range(4):
    for j in range(4):
        total += len(board[i][j])
print(total)