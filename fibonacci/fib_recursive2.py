#0,1,1,2,3,5,....
s={0:0,1:1}
def fib(n):
    if n not in s:
        s[n]= fib(n-1)+fib(n-2)
    return s[n]

num=0
print(fib(num))
#this addition makes the program store the values instead of process them