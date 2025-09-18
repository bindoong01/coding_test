a,b = input().split()


c = a.replace('5','6')
d = b.replace('5','6')

e = a.replace('6','5')
f = b.replace('6','5')

min = int (e) + int (f)
max = int (c) + int (d)

print(min,max)


