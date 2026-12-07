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
        diff[i+K] ^= 1
        cnt += 1
print(cnt)