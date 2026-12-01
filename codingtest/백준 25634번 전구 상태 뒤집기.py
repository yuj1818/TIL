import sys

input = sys.stdin.readline
n = int(input())
a = list(map(int, input().split()))
b = list(map(int, input().split()))
init_v = sum(a[i] for i in range(n) if b[i])
dp = [0] * n
for i in range(n):
    if b[i]:
        dp[i] = -a[i]
    else:
        dp[i] = a[i]
v = 0
max_v = -float('inf')
for i in range(n):
    v += dp[i]
    max_v = max(max_v, v)
    if v < 0:
        v = 0
print(init_v + max_v)
