day = 24
a , b , c , m = map(int,input().split())
work = 0
hp = 0
for i in range(0,24):
    if(hp > m ):
        hp -= c
    elif(hp+a <= m):
        hp += a
        work += b
    elif(hp+a > m):
        hp -= c
        if(hp < 0):
            hp = 0
   
        
print(work)
        
