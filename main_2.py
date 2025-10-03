def linear_regression_recursive(x, y, n):
    sx, sy, sxy, sx2 = 0, 0, 0, 0
    for i in range(n):
        sx += x[i]
        sy += y[i]
        sxy += x[i] * y[i]
        sx2 += x[i] ** 2
    if n * sx2 - sx ** 2 == 0 or n == 0:
        return 0, 0
    k = (n * sxy - sx * sy) / (n * sx2 - sx ** 2)
    b = (sx2 * sy - sx * sxy) / (n * sx2 - sx ** 2)
    return k, b


# x = [1, 2, 3, 4, 5]
# y = [2, 4, 6, 8, 10]
x, y = [], []
n = int(input())
for i in range(n):
    x.append(int(input()))
    y.append(int(input()))
k, b = linear_regression_recursive(x, y, n)
print("y = " + str(k) + "x + " + str(b))