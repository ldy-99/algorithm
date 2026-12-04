# 백준 17609 (투 포인터)
import sys
input = sys.stdin.readline

def is_valid(ch):
    if ch == ch[::-1] :
        return True
    return False

# return 1 -> 문자 하나 삭제해서 팰린드롬
# return 2 -> 문자 두개 이상 삭제해야 되는 경우
# return 0 -> 이미 팰린드롬

def solution(ch):
    N = len(ch)
    left = 0
    right = N-1
    while left <= right :
         if ch[left] == ch[right] :
            left += 1
            right -= 1
         else:
             # left 와 right 가 다르다면 둘 중 하나를 삭제해보고 팰린드롬인지 확인해본다.
             text = ch[:left] + ch[left+1:]
             if is_valid(text) :
                 return 1
             text = ch[:]
             text = ch[:right] + ch[right+1:]
             if is_valid(text):
                 return 1
             return 2
    return 0
T = int(input())
for _ in range(T):
    ch = input().strip()
    ans = solution(ch)
    print(ans)