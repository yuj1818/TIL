import sys

input = sys.stdin.readline
n = int(input())
s = input().rstrip()
i, ans = 0, 0
while i < n:
    if s[i + 3 : i + 4] != '0' and int(s[i : i + 3]) <= 641:
        i += 3
    elif s[i + 2 : i + 3] == '0':
        i += 1
    else:
        i += 2
    ans += 1
print(ans)
