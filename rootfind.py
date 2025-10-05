from misc import sign


def bisection(func, a, b, iterations, threshold = 0.001):
    #Base case
    if sign(func(a)) == sign(func(b)):
        return "Cannot guarantee a root"

    for i in range(1, iterations + 1): #Repeats a number of times equal to iterations
        p = a + (b - a) / 2 #Midpoint
        fp = func(p)
        if fp == 0 or (b - a) / 2 <= threshold:
            #Approximation found; returns p, f(p), and the number of iterations required
            return p, fp, i

        #Compresses the range
        if sign(fp) == sign(func(a)):
            a = p
        else:
            b = p

    #No more iterations
    return "All iterations used"


def newton(func, derivative, p0, iterations, threshold = 0.001):
    p = None
    for i in range(1, iterations + 1): #Repeats a number of times equal to iterations
        p = p0 - func(p0) / derivative(p0) #Iteration
        if abs(p - p0) <= threshold:
            #Approximation found; returns p, p0, f(p), and the number of iterations required
            return p, p0, func(p), i
        if i < iterations: #Keeps the previous value on the last iteration
            p0 = p

    #No more iterations; returns p, p0, f(p), and the failure message
    return p, p0, func(p), "All iterations used"


def secant(func, p0, p1, iterations, threshold = 0.001):
    p = None
    for i in range(2, iterations + 1): #Repeats a number of times equal to iterations
        fp0, fp1 = func(p0), func(p1)
        p = p1 - fp1 * (p1 - p0) / (fp1 - fp0) #Iteration
        if abs(p - p1) <= threshold:
            #Approximation found; returns p, p1, f(p), and the number of iterations required
            return p, p1, func(p), i
        if i < iterations: #Keeps the previous values on the last iteration
            p0, p1 = p1, p

    #No more iterations; returns p, p1, f(p), and the failure message
    return p, p1, func(p), "All iterations used"