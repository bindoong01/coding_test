a = 0

b = int(input())

c = -1

while(b>0):
    q = b // 300 ; b -= q * 300
    w = b // 60 ; b -= w * 60
    e = b // 10 ; b -= e * 10

    if(b >= 1 and b <= 9):
        print(c)
        break 

    print(q,w,e)
    break





