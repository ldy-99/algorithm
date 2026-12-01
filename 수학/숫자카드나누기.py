# 프로그래머스 숫자카드나누기(최대공약수)
# for - else 의 활용도

from math import gcd
def solution(arrayA, arrayB):
    answer = 0
    AA = gcd(*arrayA)
    BB = gcd(*arrayB)
    
    for b in arrayB :
        if b % AA == 0 :
            break
    else:
        # 갱신 조건 : 모든 배열의 원소를 확인한 뒤 (for-else)
        answer = max(answer,AA)
    for a in arrayA :
        if a % BB == 0 :
            break
    else:
        answer = max(answer,BB)
    return answer