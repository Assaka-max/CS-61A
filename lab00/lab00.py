# def falling(n, k):
#     sum = 1
#     while k > 0:
#         sum = sum * n
#         n -= 1
#         k -= 1
#     return sum
# print(falling(4,3))


# def divisible_by_k(n, k):
#     sum = 0
#     index = 1
#     while index <= n:
#         if index % k == 0:
#             sum += 1
#         index = index + 1
#     return sum

# print(divisible_by_k(10,2))

# def two_of_three(i, j, k):
#     max = i
#     if max < j:
#         max = j
#     if max < k:
#         max = k
#     sum = 0
#     if i != max:
#         sum += i*i
#     if j != max:
#         sum += j*j
#     if k != max:
#         sum += k*k 

#     return sum
# print(two_of_three(1,2,3))


# def middle(a, b, c):

#     max, min = a, a
#     if b > max:
#         max = b
#     if c > max:
#         max = c
#     if b < min:
#         min = b
#     if c < min:
#         min = c
#     if a < max and a > min:
#         return a
#     elif b < max and b > min:
#         return b
#     elif c < max and c > min:
#         return c
# print(middle(2,5,4))

# def largest_factor(n):
#     res = 1
#     for index in range(1,n):
#         if n % index == 0:
#             res = index
#     return res
# print(largest_factor(80))

# def multiple(a, b):
#     res = 2
#     while res % a != 0 or res % b != 0:
#         res += 1
#     return res
# print(multiple(3,4))

# 反转级联
def inverse_cascade(n):
    grow(n)
    print(n)
    shrink(n)

def f_then_g(f, g, n):
    if n:
        f(n)
        g(n)

grow = lambda n: f_then_g(grow, print, n//10)
shrink = lambda n: f_then_g(print, shrink, n//10)
# inverse_cascade(12345)

# 斐波那契
def fib(n):
  if n == 0:
    return 0
  elif n == 1:
    return 1
  else: return fib(n-1)+fib(n-2)

# print(fib(36))

# 计算分区
def count_partitions(n, m):
    if n==0:
       return 1
    elif n < 0:
       return 0
    elif m==0:
       return 0
    else:
        with_m = count_partitions(n-m, m)
        without_m = count_partitions(n, m-1)
        
# 柯里化
def add(n,y):
    return n+y
lambda_curry2 = lambda func: lambda x: lambda y: func(x,y)
print(lambda_curry2(add)(5)(5))