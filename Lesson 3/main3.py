def sum(n):

    if n == 0:
        return 0 
    
    else:
        return n+sum(n-1)
    

n = int(input("pick a number : "))
ans = sum(n)

print("The sum of {} is {}".format(n,ans))