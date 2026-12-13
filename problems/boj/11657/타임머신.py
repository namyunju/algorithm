'''
N개의 도시, M개의 버스
A부터 B까지 C의 시간이 걸림
C는 음수가 가능.

1번 도시에서 출발해 나머지 도시까지 최단 시간 구하기
단, 무한히 오래 전으로 되돌릴 수 있다면 -1을 출력
그 외에는 도시별 소요 최단 시간을 출력
경로가 없다면 -1 출력
'''
'''
음의 가중치가 가능 >> 벨만 포드

1번도시부터 나머지 도시까지의 소요 시간을 dist로 관리
dist = [INF] * (N+1)

모든 간선들을 N번 순회하며 최단 거리를 갱신

N번째 순회에도 갱신이 일어난다면 음수 사이클이 존재 >> -1 출력
'''

import sys
input = sys.stdin.readline

N, M = map(int, input().split())
INF = float('inf')
dist = [INF] * (N + 1)
edge = []
for _ in range(M):
    A, B, C = map(int, input().split())
    edge.append((A, B, C))

dist[1] = 0

neg_cycle = False
# 모든 간선을 N번 순회
for _ in range(N):
    # 모든 간선 순회
    for i in range(M):
        # 출발점에서 도달 가능 여부 확인
        s, e, d = edge[i][0], edge[i][1], edge[i][2]

        # 출발점에서 도달 불가능하다면 패스
        if dist[s] == INF:
            continue
            
        # 거리 갱신
        if dist[s] + d < dist[e]:
            dist[e] = dist[s] + d
            if _ == N-1:
                neg_cycle = True

if neg_cycle:
    print(-1)
else:
    for i in range(2, N+1):
        print(dist[i] if dist[i] != INF else -1)