
n = int(input())

com = list(map(int, input().split()))
stock = list(map(int, input().split()))
cost = list(map(int, input().split()))

budget = int(input())

ans = 0
left = 0
right = 10**9

while left <= right:
    mid = (left + right) // 2

    total = 0

    for j in range(n):
        required = com[j] * mid
        needed = max(0, required - stock[j])

        total += needed * cost[j]

    if total <= budget:
        ans = mid
        left = mid + 1
    else:
        right = mid - 1

print(ans)
