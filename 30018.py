a = int(input())
b = list(map(int,input().split()))
c = list(map(int,input().split()))
sum = 0
for i in range(0,a):
    sum += abs(b[i]-c[i])
print(sum//2)