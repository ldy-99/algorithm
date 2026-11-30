# 프로그래머스 상담원 인원(우선순위큐,백트래킹)

from collections import defaultdict
import heapq

def calc_wait(req,m) :
    pq = [0] * m
    total_wait = 0
    
    for start,duration in req :
        finish = heapq.heappop(pq)
        
        if finish > start :
            total_wait += finish - start
            heapq.heappush(pq,finish + duration)
        else:
            heapq.heappush(pq,start + duration)
    return total_wait

def solution(k, n, reqs):
    answer = float('inf')
    # 최소 1명씩 배정
    mentors = [1] * k
    #cases = []
    
    request = defaultdict(list)
    for start,duration,category in reqs :
        request[category].append((start,duration))
    
    def dfs(idx,remain):
        nonlocal answer
        if remain == 0 :
            total = 0
            for i in range(k):
                total += calc_wait(request[i+1] , mentors[i])
            #cases.append(mentors[:])
            answer = min(answer , total)
            return

        for i in range(idx,k):
            mentors[i] += 1
            dfs(i,remain-1)
            mentors[i] -= 1
    dfs(0,n-k)
    return answer