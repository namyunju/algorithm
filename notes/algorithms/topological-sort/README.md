# 위상 정렬

사이클이 없는 유향 그래프에서 간선의 방향을 거스르지 않으면서 정점들을 일렬로 나열하는 알고리즘.

## 용어 
- 위상: 사물이나 현상이 놓인 위치, 상태, 비중 등
- 정렬: 항목이나 데이터를 정해진 기준에 따라 배열하는 것. 숫자는 값의 크기, 문자는 사전 순서에 따라 정렬시키는 경우가 많음.
- 위상 정렬: 대상 간의 선후 관계(간선 방향)를 기준으로 정점들을 배열. 
- 진입차수: 어떤 노드 N으로 향하는 간선의 개수
- 진출차수: 어떤 노드 N에서 다른 노드로 향하는 간선의 개수

## 위상 정렬이 가능하기 위한 조건 (DAG: Directed Acyclic Graph)
- 유향 그래프: 방향이 곧 정렬의 기준이 됨. 
- 순환(사이클)이 존재하지 않음: 사이클이 존재하게 될 시 정점간의 선후 관계가 불분명해짐. (진입 차수가 0인 정점이 사라지는 구간이 발생함.)

## 특징
- 정렬 결과가 여러 가지 존재할 수 있음. (A->B, A->C, B->D, C->D 라면 A->B->C->D 도 가능하고 A->C->B->D도 가능함.)
- Kahn 알고리즘과 DFS 방식이 가능
- 두 방식 모두 O(V+E)의 시간 복잡도. (V: 정점 E: 간선) 모든 정점과 간선을 각각 한 번씩 처리하기 때문.

### Kahn 알고리즘
진입 차수 기반 위상 정렬

진입 차수가 0인 정점(선행 작업이 완료된)부터 처리하면서 새롭게 진입 차수가 0인 정점을 큐에 추가

```
def topological_sort(graph, indegree, V):
    queue = deque()
    result = []

    # 초기 세팅. 
    # 진입 차수가 0인 정점 삽입
    for i in range(1, V+1):
        if indegree[i] == 0:
            queue.append(i)

    while queue:
        now = queue.popleft()
        result.append(now)

        # 처리한 정점의 다음 정점의 진입 차수를 1 줄임
        for nxt in graph[now]:
            indegree[nxt] -= 1

            # 해당 정점 진입 차수가 0이 되면 큐에 추가
            if indegree[nxt] == 0:
                queue.append(nxt)

    # 더 이상 진입 차수가 0인 정점이 없는데
    # 정렬 결과 속 정점 개수가 V가 아니라면
    # 사이클이 존재한다는 의미
    if len(result) != V:
        return None
    
    return result
```

### DFS
깊이 우선 탐색으로 모든 후행 정점을 먼저 탐색하고 탐색이 종료된 순서의 역순으로 정렬

```
def topological_sort(graph, V):
    visited = [0] * (V+1)
    result = []

    # 탐색 
    def dfs(now):
        # 현정점 탐색 시작
        visited[now] = 1

        for nxt in graph[now]:
            # 탐색 중인 정점에 재도달 시 사이클이 존재한다는 뜻
            if visited[nxt] == 1:
                return False
            
            # 미방문 정점인 경우 재귀호출
            if visited[nxt] == 0:
                # 하위 dfs에서 사이클 발견 시 상위로 전달
                if not dfs(nxt):
                    return False

        # 모든 후행 정점의 탐색이 완료됨
        visited[now] = 2

        result.append(now)

        return True

    for i in range(1, V+1):
        if visited[i] == 0:
            if not dfs(i):
                return None
    
    return result[::-1]
```
- 후위 순회: 모든 후행 정점의 탐색이 끝난 후 현재 정점을 저장
- 방문 상태 3단계 관리: 미방문, 탐색중, 탐색 완료 세 가지로 정점 방문을 구분

## 활용
실행 순서를 결정하는 것뿐만 아니라 의존성을 충족하면서 실행 가능한 작업을 찾아낼 수 있음.
- 작업 스케줄링
- 종속성 처리
- 사이클 감지
- 부분 정렬