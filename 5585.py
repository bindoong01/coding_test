money = 1000
coin = [500,100,50,10,5,1]
n = int(input())
money = money - n
i = 0
count = 0
while(money >0):
    if(coin[i] > money):
        i += 1
        continue
    else:
        money -= coin[i]
        count += 1

print(count)