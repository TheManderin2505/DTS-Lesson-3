def factorial(n):
    #stop case
    if n == 0 or n == 1:
        return 1 
    #recursive case
    else:
        return n * factorial(n-1)
    
n = int(input("pick a number : "))
ans = factorial(n)


print("The Factorial of {} is {}".format(n,ans))