# 백준 11577 그리디,차분배열
import sys
input = sys.stdin.readline

N,K = map(int,input().split())
arr = list(map(int,input().split()))
diff = [0] * (N+1)
state = 0
cnt = 0

for i in range(N):
    # 기존의 반전효과 종료
    state ^= diff[i]
    
    # 현재 전구 상태 확인
    if arr[i] ^ state == 1 :
        if i + K > N :
            print('Insomnia')
            sys.exit(0)
        
        # 새로운 반전효과
        state ^= 1
        diff[i] ^= 1
        diff[i+K] ^= 1
        cnt += 1
print(cnt)

# 그리디: 현재 위치에서 필요한 행동을 결정한다.

# XOR: 반전 효과의 홀짝 여부만 관리한다.

# 차분 배열: 구간 전체를 변경하지 않고 변화의 경계를 관리한다.

# 최적화: 구간 연산을 O(K)에서 O(1)로 줄인다.