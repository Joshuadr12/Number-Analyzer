import numpy as np
# import sympy as sp

def Gradient(x, f, df, iterations = 1000, learnRate = 0.01):
    point = (x, f(x))
    for n in range(iterations):
        newX = point[0] - learnRate * df(point[0])
        newY = f(newX)
        point = (newX, newY)
    return point

# Joshua's Function
def Steepest(x, f, grad, iterations = 1000, threshold = 1e-3):
    # Steps 1, 2, and 15
    for n in range(iterations):

        # Step 3
        g1 = f(x)
        z = grad(x)
        z0 = np.linalg.norm(z)

        # Step 4
        if z0 == 0:
            return x, g1, "Zero gradient"

        # Step 5
        z = [m / z0 for m in z]
        a1 = 0
        a3 = 1
        g3 = f([x[m] - a3 * z[m] for m in range(len(x))])

        # Step 6
        while g3 >= g1:

            # Step 7
            a3 /= 2
            g3 = f([x[m] - a3 * z[m] for m in range(len(x))])

            # Step 8
            if a3 <= threshold / 2:
                return x, g1, "No likely improvement"

        # Step 9
        a2 = a3 / 2
        g2 = f([x[m] - a2 * z[m] for m in range(len(x))])

        # Step 10
        h1 = (g2 - g1) / a2
        h2 = (g3 - g2) / (a3 - a2)
        h3 = (h2 - h1) / a3

        # Step 11
        a0 = 0.5 * (a2 - h1 / h3)
        g0 = f([x[m] - a0 * z[m] for m in range(len(x))])

        # Step 12
        a = 0
        g = min(g0, g1, g2, g3)
        for i in [a0, a1, a2, a3]:
            if f([x[m] - i * z[m] for m in range(len(x))]) == g:
                a = i

        # Step 13
        x = [x[m] - a * z[m] for m in range(len(x))]

        # Step 14
        if abs(g - g1) <= threshold:
            return x, g1, "Success"

    # Step 16
    return None, None, "Maximum iterations reached"


# Ethan's Function
def steepestdescent(x,tol,N,func,grad):
  n = len(x)

  """Step 1"""
  #print("Step 1")
  k = 1

  """Step 2"""
  #print("Step 2")
  while k <= N:

    """Step 3"""
    #print("Step 3")
    g1 = func(x)
    #print("g1 = " + str(g1))
    z = grad(x)
    z0 = np.linalg.norm(z)

    """Step 4"""
    if z0 == 0:
      #print("Step 4")
      return "Zero Gradient", x, g1

    """Step 5"""
    #print("Step 5")
    for i in range(0, len(z)):
      z[i] = z[i]/z0
    a1 = 0
    a3 = 1
    g3 = func([x[m] - a3 * z[m] for m in range(n)])
    #print("g3 = " + str(g3))

    """Step 6"""
    while g3 >= g1:

      """Step 7"""
      a3 = a3/2
      g3 = func([x[m] - a3 * z[m] for m in range(n)])

      """Step 8"""
      if a3 < tol/2:
        return "No likely improvement", x, g1

    """Step 9"""
    #print("Step 9")
    a2 = a3/2
    g2 = func([x[m] - a2 * z[m] for m in range(n)])

    """Step 10"""
    #print("Step 10")
    h1 = (g2-g1)/a2
    h2 = (g3-g2)/(a3-a2)
    h3 = (h2-h1)/a3

    """Step 11"""
    a0 = 0.5 * (a2-h1/h3)
    g0 = func([x[m] - a0 * z[m] for m in range(n)])

    """Step 12"""
    g = min(g1,g2,g3,g0)
    a = 0
    for i in [a0,a1,a2,a3]:
      if func([x[m] - i * z[m] for m in range(len(x))]) == g:
        a = i

    """Step 13"""
    for i in range(n):
      x[i] = x[i] - a * z[i]

    """Step 14"""
    if abs(g - g1) < tol:
      #print("g = " + str(g))
      return x,g

    """Step 15"""
    k += 1

  """Step 16"""
  return "Maximum number of iterations reached"