#0,1,1,2,3,5,......
def fib(n):
    if n==0:
        return 0
    first=0
    second=1
    for i in range(n):
        first, second=second, second+first
    return second

num=7
print(fib(num))
#this time the fundtion start calculating until rech the number, and it is so fast.