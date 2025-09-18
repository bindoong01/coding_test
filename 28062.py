n = int(input())
list1 = list(map(int,input().split()))

result = 0
a = 1000

for i in list1:
    result += i
    if(i % 2 == 1 and a > i):
        a = i

if(result % 2 == 1):
    result -= a

if(result % 2 == 1):
    result = 0

print(result)

