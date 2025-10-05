# # WARNING: Do not execute these functions without caution.

# def Arrow(b, p, a):
#     if a <= 1:
#         return b ** p
#     result = b
#     for n in range(p - 1):
#         result = Arrow(b, result, a - 1)
#     return result

# G = lambda n: Arrow(3, 3, (4 if n <= 1 else G(n-1)))
# Grahams = lambda: G(64)


# def BEAFOperator(a, b, c, d):
#     if min(a, b) <= 1:
#         return a
#     if d <= 1:
#         return Arrow(a, b, c)
#     if c <= 1:
#         result = a
#         for n in range(b - 1):
#             result = BEAFOperator(a, a, result, d - 1)
#     result = a
#     for n in range(b - 1):
#         result = BEAFOperator(a, result, c - 1, d)
#     return result