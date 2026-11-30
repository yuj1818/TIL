import sys

input = sys.stdin.readline
n, m = map(int, input().split())
dp = [0] * (n + 1)
dp[0] = 1
mod = 1000000007
for i in range(1, n + 1):
    dp[i] = dp[i - 1]
    if i >= m:
        dp[i] = (dp[i] + dp[i - m]) % mod
    else:
        dp[i] %= mod
print(dp[-1] % mod)
