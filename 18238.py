list1 = list(input())

n = 'A'

count = 0

for i in list1:
    left = ord(n) - ord(i)
    right = ord(i) - ord(n)
    if(left < 0):
        left += 26
    if (right < 0):
        right += 26
    count += min(left,right)
    n = i
print(count)