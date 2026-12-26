'''
과제별 마감일과 점수가 존재.
하루에 과제 하나 가능. 
점수 최댓값 구하기.
'''
'''
마감일이 넉넉한 작업들은 모두 수행 가능

마감일이 겹치는 작업끼리 경쟁 >> 점수가 높은 애들

점수가 높은애들부터 마감기한 남는 자리 있으면 넣고 없으면 패스 

앞서 남은 자리가 있느냐 없느냐를 빠르게 판단하는 방법
근데 최적으로 넣을 자리를 빠르게 판단할 수는 없을까? 
전부 보는 수밖에
'''
import sys
input = sys.stdin.readline
import heapq

N = int(input())
heap = []
result = [0] * 1001
ans = 0
for _ in range(N):
    d, w = map(int, input().split())
    heapq.heappush(heap,(-w, d))

while heap:
    score, day = heapq.heappop(heap)
    for i in range(day, 0, -1):
        if result[i] == 0:
            result[i] = -score
            ans -= score
            break

print(ans)

        