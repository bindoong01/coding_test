string = list(input())
korea = ['K','O','R','E','A']
n = 0
count = 0

for i in string:
    if(n > 4):
        n = 0
    if(i == korea[n]):
        count += 1
        n += 1
    

print(count)
