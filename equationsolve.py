def GMwBS (size, array):
    #Gaussian Elimination
    for i in range(size - 1):
        candidates = [p for p in range(i, size) if array[p][i] != 0]
        if len(candidates) == 0:
            return "No unique solution", array
        p = max(candidates)
        if p != i:
            array[p], array[i] = array[i], array[p]
        for j in range(i + 1, size):
            m = array[j][i] / array[i][i]
            array[j] = [array[j][n] - m * array[i][n] for n in range(size + 1)]

    #Back Substitution
    if array[size - 1][size - 1] == 0:
        return "No unique solution", array
    x = [0] * (size - 1) + [array[size - 1][size] / array[size - 1][size - 1]]
    for i in range(size - 2, -1, -1):
        x[i] = (array[i][size] - sum([array[i][j] * x[j] for j in range(i + 1, size)])) / array[i][i]
        return x, array


def P(x, xArray, p):
    result = p[0]
    for n in range(1, len(p)):
        product = p[n]
        for m in range(n):
            product *= x - xArray[m]
        result += product
    return result


def NewtonDDF(x, y):
    n = len(x)
    F = [[y[m]] for m in range(n)]
    for i in range(1, n):
        for j in range(1, i + 1):
            F[i].append((F[i][j - 1] - F[i - 1][j - 1]) / (x[i] - x[i - j]))
    return [F[m][m] for m in range(n)]


def S(x, sx, a):
    result = 0
    for n in range(len(a)):
        result += a[n] * (x - sx) ** n
    return result


def NCS(x, y):
    n = len(x)
    h = [x[i + 1] - x[i] for i in range(n - 1)]
    a = [3 * (y[i + 1] - y[i]) / h[i] - 3 * (y[i] - y[i - 1]) / h[i - 1] for i in range(1, n - 1)]
    l, m, z = [1], [0], [0]
    for i in range(1, n - 1):
        l.append(2 * (x[i + 1] - x[i - 1]) - h[i - 1] * m[i - 1])
        m.append(h[i] / l[i])
        z.append((a[i - 1] - h[i - 1] * z[i - 1]) / l[i])
        
    l.append(1)
    z.append(0)
    c = [0] * n
    b = [0] * (n - 1)
    d = [0] * (n - 1)
    for j in range(n - 2, -1, -1):
        c[j] = z[j] - m[j] * c[j + 1]
        b[j] = (y[j + 1] - y[j]) / h[j] - h[j] * (c[j + 1] + 2 * c[j]) / 3
        d[j] = (c[j + 1] - c[j]) / 3 * h[j]
    return y, b, c, d