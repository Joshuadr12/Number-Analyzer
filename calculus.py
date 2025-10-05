def TwoPoint(x, y):
    return (y[1] - y[0]) / (x[1] - x[0])

def ThreePoint(x, y):
    return (y[2] - y[0]) / 2 / (x[1] - x[0])

def FivePoint(x, y):
    return (y[0] - 8 * y[1] + 8 * y[3] - y[4]) / 12 / (x[1] - x[0])

def Derivatives(x, y):
    result = [TwoPoint(x, y)]
    result.append(ThreePoint(x, y))
    result.append(FivePoint(x, y))
    for n in range(3, len(x) - 2):
        result.append(FivePoint(x[n - 2:], y[n - 2:]))
    result.append(ThreePoint(x[-3:], y[-3:]))
    result.append(TwoPoint(x[-2:], y[-2:]))
    return result

def CSR(func, a, b, n):
    h = (b - a) / n
    xi = [func(a) + func(b), 0, 0]
    for i in range(1, n):
        x = a + i * h
        if i % 2 == 0:
            xi[1] += func(x)
        else:
            xi[2] += func(x)
    return h * (xi[0] + 2 * xi[1] + 4 * xi[2]) / 3

def ASR(func, a, b, t, n, l = None):
    if l == None:
        return ASR(func, a, b, t * 10, n, 1)
    if l > n:
        return None

    h = (b - a) / 2
    fa, fc, fb = func(a), func(a + h), func(b)
    s = h * (fa + 4 * fc + fb) / 3
    fd, fe = func(a + h / 2), func(a + 1.5 * h)
    s1 = h * (fa + 4 * fd + fc) / 6
    s2 = h * (fc + 4 * fe + fb) / 6
    if abs(s1 + s2 - s) < t:
        return s1 + s2

    left = ASR(func, a, a + h, t / 2, n, l + 1)
    right = ASR(func, a + h, b, t / 2, n, l + 1)
    if left == None or right == None:
        return None

    return left + right