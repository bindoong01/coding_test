n = int(input())
list1 = [1,2]
a = 0
if(n % 2 ==1 ):
    for i in range(0,n-1):
        print(list1[a],end=" ")
        a += 1
        if(a > 1):
            a = 0
    print(3,end=" ")

if(n % 2 == 0):
    for i in range(n):
        print(list1[a],end=" ")
        a += 1
        if(a > 1):
            a = 0
    
