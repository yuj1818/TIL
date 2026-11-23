import sys

input = sys.stdin.readline
n, k = map(int, input().split())
s = input().rstrip()
dp = [0] * n
dp[0] = 1
for i in range(n - 1):
    if not dp[i]:
        continue
    if i + k < n and s[i + k] == '_':
        dp[i + k] = 1
    if s[i + 1] == '_':
        dp[i + 1] = 1
print('YES' if dp[-1] else 'NO')
