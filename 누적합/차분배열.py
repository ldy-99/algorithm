# 프로그래머스 2차원 차분배열 활용
def solution(board, skill):
    answer = 0
    N = len(board)
    M = len(board)
    
    diff = [[0] * (M+1) for _ in range(N+1)]
    
    # 공격 , 아군 회복 2종류로 나뉨
    # 사각형 부호 관계를 파악하고 상쇄되는 원리를 이해
    for s in skill:
        r1,c1,r2,c2,num = s[1],s[2],s[3],s[4],s[5]
        if s[0] == 1 :
            diff[r1][c1] -= num
            diff[r1][c2+1] -= num
            diff[r2+1][c1] -= num
            diff[r2+1][c2+1] -= num
        else:
            diff[r1][c1] += num
            diff[r1][c2+1] += num
            diff[r2+1][c1] += num
            diff[r2+1][c2+1] += num

    for y in range(N):
        for x in range(1, M):
            diff[y][x] += diff[y][x-1]

    for x in range(M):
        for y in range(1, N):
            diff[y][x] += diff[y-1][x]

    for y in range(N):
        for x in range(M):
            if board[y][x] + diff[y][x] > 0:
                answer += 1
    return answer