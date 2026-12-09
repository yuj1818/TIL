import sys

input = sys.stdin.readline
n = int(input())
s = []
ans = 0
for _ in range(n):
    a = list(map(int, input().split()))
    if a[0] == 0:
        if not s:
            continue
        cur = s.pop()
        cur[2] -= 1
        if cur[2] == 0:
            ans += cur[1]
        else:
            s.append(cur)
    else:
        a[2] -= 1
        if a[2] == 0:
            ans += a[1]
        else:
            s.append(a)
print(ans)
