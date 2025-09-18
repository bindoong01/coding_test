n,m = map(int,input().split())
count = 0
list1 = []
idx = 0
result = 0
for i in range(m):
    a,b = map(int,input().split())
    list1.append(a)
    
list1.sort(reverse = True)

while(result != m-1):
    if (list1[idx] >= n):
        idx += 1
        result += 1
    elif(list1[idx] < n):
        count += n - list1[idx]
        result += 1
        idx += 1

print(count)
