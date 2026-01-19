def fibanachi(n):
    #
    if n == 0:
        return 0

    elif n == 1 or n == 2:
        return 1 

    else:
        return (fibanachi(n-1)+fibanachi(n-2))


n = int(input("pick a number"))
ans = fibanachi(n)
seqnce = []

print("The fibanachi of {} is {}".format(n,ans))
for i in range(0,n):
    print(fibanachi(i),end=", ")


#print("The fibanachi sequence of {} is {}".format(n,seqnce))