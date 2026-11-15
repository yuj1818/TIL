import sys

input = sys.stdin.readline
MAX = float('inf')
n = int(input())
dp = [0] * (n + 1)
for x in [1, 2, 5, 7]:
    if n < x:
        break
    dp[x] = 1
for i in range(2, n + 1):
    dp[i] = min(
        dp[i - 1] + 1,
        dp[i - 2] + 1,
        (dp[(i - 5)] if i > 4 else MAX) + 1,
        (dp[i - 7] if i > 6 else MAX) + 1,
    )
print(dp[-1])
