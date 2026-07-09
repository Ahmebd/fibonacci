#fib: 0,1,1,2,3,5,....
def fib(n):
    if n < 2:
        return n
    return fib(n-1)+fib(n-2)

num=0
print(fib(num))
#please notie: this way to find the number it effactive in numers less than 10