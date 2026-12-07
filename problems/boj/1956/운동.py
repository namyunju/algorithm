'''
V개 마을 E개 도로
일방통행

최소길이의 사이클을 찾고 싶다 

시작점으로 다시 돌아오기까지의 최단거리 
경로를 못 찾는 경우 -1을 출력
'''
'''
각 지점에서 모든 지점까지의 최단거리를 구하고

각 지점이 출발지점인 경우 
다른 지점까지의 거리 + 돌아오는 거리의 최솟값을 구하기 
플로이드 워셜

중요!
사이클의 최단 거리를 구하는 것이므로
초기 graph[i][i] = 0 이 아닌 INF 로 두어서 본래 위치로 돌아오는 최단거리가 기록되게 함
'''
import sys
input = sys.stdin.readline
V, E = map(int, input().split())
INF = int(1e9)
# 그래프
graph = [[INF] * (V+1) for _ in range(V+1)]

# 간선 정보
for _ in range(E):
    a, b, c = map(int, input().split())
    graph[a][b] = c

# 최단거리
for k in range(1, V+1):
    gk = graph[k]
    for j in range(1, V+1):
        gj = graph[j]
        gjk = gj[k]
        # 최적화: 도달 불가능하면 패스
        if gjk == INF:
            continue
        
        for l in range(1, V+1):
            cost = gjk + gk[l]
            if cost < gj[l]:
                gj[l] = cost


ans = min(graph[i][i] for i in range(1, V+1))
print(-1 if ans == INF else ans)
    

    