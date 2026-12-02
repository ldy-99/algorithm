import sys
input = sys.stdin.readline

N,M = map(int,input().split())
board = [list(map(int,input().split())) for _ in range(N)]

remain = sum(sum(row) for row in board)
answer = 0

while remain > 0 :
    last_col = 0
    answer += 1
    
    for r in range(N):
        # 로봇은 왼쪽으로 이동할 수 없음
        for c in range(last_col , M):
            if board[r][c] == 1 :
                board[r][c] = 0
                remain -= 1
                last_col = c
print(answer)