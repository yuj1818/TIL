import sys

input = sys.stdin.readline
n = int(input())
a = list(map(int, input().split()))
b = list(map(int, input().split()))
m = int(input())
c = list(map(int, input().split()))
s = [b[i] for i in range(n) if not a[i]]
print(' '.join(map(str, (s[::-1] + c)[:m])))
