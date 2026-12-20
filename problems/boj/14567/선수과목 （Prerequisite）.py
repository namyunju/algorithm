# 각 과목별 이수 가능한 최소 학기
# 기존 진입 차수가 0인 과목들을 모두 처리
# 큐에 (과목번호, 최소 학기) 로 관리 
# 진입 차수가 0이 되는 순간 해당 과목의 최소 학기는 이전 과목의 최소학기 + 1
from collections import deque

N, M = map(int, input().split())

# 진입차수
indegree = [0] * (N+1)
# 간선 
graph = [[] for _ in range(N+1)]

for _ in range(M):
    A, B = map(int, input().split())
    graph[A].append(B)
    indegree[B] += 1
    
# 과목별 최소 학기 수
result = [0] * (N+1)

q = deque()
for i in range(1, N+1):
    if indegree[i] == 0:
        result[i] = 1
        q.append((i, 1))

while q:
    now, sem = q.popleft()
    for nxt in graph[now]:
        indegree[nxt] -= 1
        if indegree[nxt] == 0:
            result[nxt] = sem+1
            q.append((nxt, sem+1))

print(*result[1:])
    