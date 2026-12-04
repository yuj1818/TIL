from heapq import heappush, heappop
import sys

input = sys.stdin.readline
n, m = map(int, input().split())
hq = []
for x in map(int, input().split()):
    heappush(hq, x)
for _ in range(m):
    x, y = heappop(hq), heappop(hq)
    heappush(hq, x + y)
    heappush(hq, x + y)
print(sum(hq))
