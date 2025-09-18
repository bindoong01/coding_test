n = int(input())
list1 = [0,1,2]
list2 = list(map(int,input().split()))
count = 0
d = 0

for i in list2:
    if(list1[d] == i):
        count += 1
        d += 1
        if(d == 3):
            d = 0
       
    else:
        continue

print(count)


