def hanoi_tower(a, b, c, n):
    if n == 1:
        print(a, "->", b)
        return
    hanoi_tower(a, c, b, n - 1)
    print(a, "->", b)
    hanoi_tower(c, b, a, n - 1)


n = int(input())
hanoi_tower('A', 'C', 'B', n)