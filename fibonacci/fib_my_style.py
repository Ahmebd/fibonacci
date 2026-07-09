#0,1,1,2,3,5,8,......
def fib(n):
    if n<2:return n
    s=[0,1]
    for i in range(2,n):
        s.insert(i,s[i-1]+s[i-2])
    return sum(s)+1,s
print(fib(7))

#i made it do the fibonacci from 0 