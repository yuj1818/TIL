from collections import deque
import sys

input = sys.stdin.readline
n = int(input())
q = deque()
history = []
for _ in range(n):
    s = input().strip().split()
    if s[0] == '1':
        q.append(s[-1])
        history.append(1)
    elif s[0] == '2':
        q.appendleft(s[-1])
        history.append(2)
    else:
        if not history:
            continue
        if history.pop() == 1:
            q.pop()
        else:
            q.popleft()
print(''.join(q) if q else 0)
