'''
해결할 과제를 선택

남은 일자가 작은 과제부터 꺼내서 

남은 일자가 작은 애들로 정렬
현재 하기로 한 작업들 점수 중 현재 점수보다 작은 게 있으면 바꿔주기

그러면 항상 하기로 한 작업 중 최솟값만 관리하면 됨. 
최소 힙으로 관리

'''
import sys
input = sys.stdin.readline
import heapq

import sys
import heapq
input = sys.stdin.readline

N = int(input())

result = []
assigns = []

for _ in range(N):
    day, score = map(int, input().split())
    assigns.append((day, score))

assigns.sort()

for day, score in assigns:
    if len(result) < day:
        heapq.heappush(result, score)

    elif result[0] < score:
        heapq.heapreplace(result, score)

print(sum(result))