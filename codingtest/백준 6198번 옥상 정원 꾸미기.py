import sys
input = sys.stdin.readline

def main():
    n = int(input())
    heights = [int(input()) for _ in range(n)]
    s = []
    ans = 0
    for x in heights:
        while s:
            if s[-1] > x: break
            s.pop()
            ans += len(s)
        s.append(x)
    while s:
        s.pop()
        ans += len(s)
    print(ans)

if __name__ == '__main__': main()
