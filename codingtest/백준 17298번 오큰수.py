import sys
input = sys.stdin.readline

def main():
    n = int(input())
    arr = list(map(int, input().split()))
    ans = [-1] * n
    s = []
    for i in range(n):
        while s and arr[s[-1]] < arr[i]:
            ans[s.pop()] = arr[i]
        s.append(i)
    print(' '.join(map(str, ans)))

if __name__ == '__main__': main()
