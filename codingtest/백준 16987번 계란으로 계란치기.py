import sys
input = sys.stdin.readline
n = int(input())
eggs = [list(map(int, input().split())) for _ in range(n)]
ans = 0

def play(x, cnt):
    global ans
    if ans >= (cnt + (n - x) * 2): return
    if x == n:
        ans = max(ans, cnt)
        return
    if eggs[x][0] <= 0:
        play(x + 1, cnt)
    else:
        sig = 0
        for i in range(n):
            if x == i or eggs[i][0] <= 0: continue
            xs, xw = eggs[x]
            ys, yw = eggs[i]
            eggs[x][0], eggs[i][0] = xs - yw, ys - xw
            play(x + 1, cnt + int(eggs[x][0] <= 0) + int(eggs[i][0] <= 0))
            eggs[x][0], eggs[i][0] = xs, ys
            sig = 1
        if not sig:
            play(x + 1, cnt)

play(0, 0)
print(ans)
