def makingcoinchange(coins,amount):
    mcm=[float('inf')]*(amount+1)
    mcm[0]=0

    for coin in coins:
        for i in range (coin,amount+1):#we taking the previous value directly if the amount is lessthan the coin value..
            mcm[i]=min(mcm[i],1+mcm[i-coin])#if amount > the coins then  we use the formula 
    return mcm[amount]



coins=[1,5,6,8]
amount=100
print(makingcoinchange(coins,amount))