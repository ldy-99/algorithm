import sys
input = sys.stdin.readline

N = int(input())
P = list(map(int, input().split()))
M = int(input())

# 숫자 0밖에 존재하지 않는 경우
if N == 1:
    print(0)
    sys.exit(0)

# 1. 가장 저렴한 숫자 찾기
# 가격이 같다면 더 큰 숫자를 선택
cheap = min(range(N), key=lambda x: (P[x], -x))

# 2. 가장 저렴한 0이 아닌 숫자 찾기
# 첫 번째 자리는 0이 될 수 없기 때문
first = min(range(1, N), key=lambda x: (P[x], -x))

# 3. 0이 아닌 숫자를 구매할 수 없는 경우
if M < P[first]:
    print(0)
    sys.exit(0)

# 4. 첫 번째 자리 구매
answer = [first]
M -= P[first]

# 5. 가장 저렴한 숫자를 반복 구매하여 최대 자릿수 확보
while M >= P[cheap]:
    answer.append(cheap)
    M -= P[cheap]

# 6. 앞자리부터 더 큰 숫자로 교체
for i in range(len(answer)):

    # 가장 큰 숫자부터 현재 숫자보다 큰 숫자까지 탐색
    for j in range(N - 1, answer[i], -1):

        # 기존 숫자를 새로운 숫자로 교체하는 데 필요한 비용
        cost = P[j] - P[answer[i]]

        # 남은 금액으로 교체할 수 있는 경우
        if M >= cost:
            M -= cost
            answer[i] = j

            # 현재 자리에서 구매할 수 있는 가장 큰 숫자를
            # 찾았으므로 다음 자리로 이동
            break
# 7. 리스트의 숫자를 문자열로 연결하여 출력
print(''.join(map(str, answer)))