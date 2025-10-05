from final import *
# from hi import *

# def g(x):
#     # z = x^4 + y^2 - 2
#     return ((x[0]**4) + (x[1]**2) - 2)

# def grad_g(x):
#     return [4 * x[0]**3, 2 * x[1]]


"""For example, try inputting the following:
    1. 'lambda x: x[0]**4 + x[1]**2 - 2'
    2. 'lambda x: [4 * x[0]**3, 2 * x[1]]'
    3. '[10,4]'
    4. '100'
    5. '0.001'
    (Sorry it's not intuitive)"""

#Example
a = lambda x: 3 * x[0]**2 - x[1]**2
b = lambda x: 3 * x[0] * x[1]**2 - x[0]**3 - 1
f = lambda x: a(x)**2 + b(x)**2
gx = lambda x: 12 * x[0] * a(x) + 2 * b(x) * (3 * x[1]**2 - 3 * x[0]**2)
gy = lambda x: 12 * x[0] * x[1] * b(x) - 4 * x[1] * a(x)
g = lambda x: [gx(x), gy(x)]
print("Joshua's function:", Steepest([1,1], f, g, 1000, 1e-3))
print("Ethan's function:", steepestdescent([1,1], 1e-3, 1000, f, g))

cont = ""
while cont == "y":
    g = eval(input("Enter a line of code for a lambda that inputs a list and returns a single value: "))
    grad_g = eval(input("Enter a line of for the gradient lambda that inputs a list and returns a list: "))
    x = eval(input("Enter a line of code for the list of initial guesses: "))
    iter = int(input("How many iterations? "))
    tol = float(input("What is the tolerance? "))
    
    print("Joshua's function:", Steepest(x, g, grad_g, iter, tol))
    print("Ethan's function:", steepestdescent(x, tol, iter, g, grad_g))

    cont = input("Enter 'y' to continue or anything else to quit: ")

print("Bye")