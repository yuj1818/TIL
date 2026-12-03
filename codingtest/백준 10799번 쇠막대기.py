import sys

input = sys.stdin.readline
sticks = input().strip()
s = []
ans = 0
for i in range(len(sticks)):
    if sticks[i] == '(':
        s.append('(')
    else:
        s.pop()
        if sticks[i - 1] == '(':
            ans += len(s)
        else:
            ans += 1
print(ans)
