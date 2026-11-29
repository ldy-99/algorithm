from collections import deque
def solution(order):
    n = len(order)
    # 기존레일
    base = deque([x for x in range(1,n+1)])
    # 보조레일
    support = [] 
    # 적재트럭
    truck = []
    
    for o in order :
        # 보조 벨트에서 먼저 꺼낼 수 있는 경우
        if support and support[-1] == o :
            truck.append(support.pop())
            # 적재했으면 컨티뉴
            continue
        
        # 기존 벨트에서 o가 나올때까지 보조벨트에 적재
        while base and o != base[0] :
            support.append(base.popleft())
        
        # 기존 벨트에 o가 남아있는지 확인
        if base and base[0] == o :
            truck.append(base.popleft())
            continue
        # 두 벨트 모두 꺼낼 수 없음
        break
    return len(truck)

# 성공하는 경우를 먼저 처리하고 continue로 넘어가면 실패 조건을 복잡하게 작성할 필요가 없다.
# 가드 절 패턴