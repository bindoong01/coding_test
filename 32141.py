n,h = map(int,input().split())

list1 = list(map(int,input().split()))

count = 0

for i in list1:
    if(h >= 0):
        h -= i
        count += 1

if (h > 0):
    print(-1)
else:
    print(count)

    
