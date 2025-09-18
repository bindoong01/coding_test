b = int(input())
number = list(map(int,input().split()))
count = 1

for i in range(len(number)-1):
    if(number[i]<=number[i+1]):
        count += 1

print(count)

