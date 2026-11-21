import sys

input = sys.stdin.readline
n = int(input())
a = list(map(int, input().split()))
dp = [1] * n
for i in range(n - 2, -1, -1):
    x = i + a[i] + 1
    if x < n:
        dp[i] += dp[x]
print(' '.join(map(str, dp)))
