from heapq import heappush, heappop
import sys

input = sys.stdin.readline
n, m = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]
k = int(input())
visited = [[0] * m for _ in range(n)]
hq = []
d = [(0, 1), (1, 0), (0, -1), (-1, 0)]
ans = []
for i in range(n):
    for j in range(m):
        if i == 0 or i == n - 1 or j == 0 or j == m - 1:
            heappush(hq, (-grid[i][j], i, j))
            visited[i][j] = 1
for _ in range(k):
    _, y, x = heappop(hq)
    ans.append(f'{y + 1} {x + 1}')
    for dy, dx in d:
        ny, nx = y + dy, x + dx
        if not (0 <= ny < n and 0 <= nx < m) or visited[ny][nx]:
            continue
        visited[ny][nx] = 1
        heappush(hq, (-grid[ny][nx], ny, nx))
print('\n'.join(ans))
