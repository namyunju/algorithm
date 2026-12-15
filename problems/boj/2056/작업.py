'''
N개의 작업
작업별 소요 시간

선행 관계 고려
최소 소요 시간
'''
'''
선행 작업의 번호가 현재 작업의 번호보다 작다는 조건

선행 작업들의 최소 완료 시간으로 현재 작업의 최소 완료 시간을 구할 수 있음
>> dp

'''
N = int(input())
dp = [0] * (N+1)

# N개의 작업
for i in range(1, N+1):
    # 소요시간, 선행관계 작업 수, 선행관계 작업번호들
    time, cnt, *prev = map(int, input().split())

    dp[i] = time

    # 선행관계 작업
    for j in prev:
        dp[i] = max(dp[i], dp[j] + time)    

print(max(dp))
    