n = int(input())
list1 = list(map(int,input().split()))
m = max(list1)
sum = 0
for i in list1:
    sum += i

sum -= m
print(sum)
