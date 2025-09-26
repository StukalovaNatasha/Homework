n = int(input())
a = input().split()
for i in a:
    k = sum(1 for j in a if i<j)
    if k==n//2:
        print(i)