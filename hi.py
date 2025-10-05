# This code was a failed attempt to automate the gradient function.

# import math as m
# import numpy as np
# import sympy as sp
# #n = number of variables
# #x = initial aproximation
# #tol = tolerance
# #N = maximum number of iterations
# #func = function

# def steepestdescent(x,tol,N,func,grad):
#   n = len(x)
    
#   """Step 1"""
#   #print("Step 1")
#   k = 1

#   """Step 2"""
#   #print("Step 2")
#   while k <= N:

#     """Step 3"""
#     #print("Step 3")
#     g1 = func(x)
#     #print("g1 = " + str(g1))
#     z = grad(x)
#     z0 = np.linalg.norm(z)

#     """Step 4"""
#     if z0 == 0:
#       #print("Step 4")
#       return "Zero Gradient", x, g1

#     """Step 5"""
#     #print("Step 5")
#     for i in range(0, len(z)):
#       z[i] = z[i]/z0
#     a1 = 0
#     a3 = 1
#     g3 = func([x[m] - a3 * z[m] for m in range(n)])
#     #print("g3 = " + str(g3))

#     """Step 6"""
#     while g3 >= g1:
        
#       """Step 7"""
#       a3 = a3/2
#       g3 = func([x[m] - a3 * z[m] for m in range(n)])

#       """Step 8"""
#       if a3 < tol/2:
#         return "No likely improvement", x, g1

#     """Step 9"""
#     #print("Step 9")
#     a2 = a3/2
#     g2 = func([x[m] - a2 * z[m] for m in range(n)])

#     """Step 10"""
#     #print("Step 10")
#     h1 = (g2-g1)/a2
#     h2 = (g3-g2)/(a3-a2)
#     h3 = (h2-h1)/a3

#     """Step 11"""
#     a0 = 0.5 * (a2-h1/h3)
#     g0 = func([x[m] - a0 * z[m] for m in range(n)])

#     """Step 12"""
#     g = min(g1,g2,g3,g0)
#     a = 0
#     for i in [a0,a1,a2,a3]:
#       if func([x[m] - i * z[m] for m in range(len(x))]) == g:
#         a = i
          
#     """Step 13"""
#     for i in range(n):
#       x[i] = x[i] - a * z[i]

#     """Step 14"""
#     if abs(g - g1) < tol:
#       #print("g = " + str(g))
#       return x,g

#     """Step 15"""
#     k += 1
      
#   """Step 16"""
#   return "Maximum number of iterations reached"

# print("hi.py")
# x= sp.Symbol('x')
# o = x**2+2
# yprime = o.diff(x)
# m = sp.lambdify(x, yprime, 'numpy')
# print(str(m(x)))

# f= 'x1**2+x2**3-2'
# print(f)

# var = 2
# for i in range(0,var):
#   print("x"+str(i))



import math as m
import numpy as np
import sympy as sp
#n = number of variables
#x = initial aproximation
#tol = tolerance
#N = maximum number of iterations
#func = function




def grad(func, n):
  g = []
  grad = []
  for i in range(1,n + 1):
    g.append(sp.diff(func, 'x' + str(i)))
    grad.append(sp.lambdify(['x' + str(j) for j in range(1, n+1)], g[i-1]))
  return grad



def steepestdescent(n,x,tol,N,func):
  for i in range(1,n+1):
    f = sp.lambdify(['x' + str(j) for j in range(1, n+1)], func)
  """Step 1"""
  #print("Step 1")
  k = 1

  """Step 2"""
  #print("Step 2")
  while k <= N:

    """Step 3"""
    #print("Step 3")
    g1 = f(*x)
    #print("g1 = " + str(g1))
    z = (grad(f,n))
    z0 = (z[0]**2 + z[1]**2)**0.5

    """Step 4"""
    if z0 == 0:
      #print("Step 4")
      return print("Zero Gradient", x, g1)

    """Step 5"""
    #print("Step 5")
    for i in range(0, len(z)):
      z[i] = z[i]/z0
    a1 = 0
    a3 = 1
    g3 = func(x[0] - a3 * z[0], x[1] - a3 * z[1])
    #print("g3 = " + str(g3))

    """Step 6"""
    while g3 >= g1:
      """Step 7"""
      a3 = a3/2
      g3 = func(x[0] - a3 * z[0], x[1] - a3 * z[1])

      """Step 8"""
      if a3 < tol/2:

        return print("No likely improvement", x, g1)

    """Step 9"""
    #print("Step 9")
    a2 = a3/2
    g2 = func(x[0] - a2 * z[0], x[1] - a2 * z[1])

    """Step 10"""
    #print("Step 10")
    h1 = (g2-g1)/a2
    h2 = (g3-g2)/(a3-a2)
    h3 = (h2-h1)/a3

    """Step 11"""
    a0 = 0.5 * (a2-(h1/h3))
    g0 = func(x[0] - a0 * z[0], x[1] - a0 * z[1])

    """Step 12"""
    g = min(g1,g2,g3,g0)
    a = 0
    for i in [a0,a1,a2,a3]:
      if func(x[0] - i * z[0], x[1] - i * z[1]) == g:
        a = i
    """Step 13"""
    for i in range(0,len(x)):
      x[i] = x[i] - a * z[i]

    """Step 14"""
    if abs(g - g1) < tol:
      print("g = " + str(g))
      return print(x,g)

    """Step 15"""
    k += 1
  """Step 16"""
  return print("Maximum number of iterations reached")

f = 'x1**2 + x2**2'
x = [1,2]
#print(help(sp.diff))
steepestdescent(2,x,0.01,100,f)