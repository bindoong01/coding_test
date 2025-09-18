a = 0 
    
g = [] 
    
print("입력")
a = int(input())
    
for i in range(a):
    g.append(int(input()))

for i in g:
    b = i // 25 ; i -= b * 25
    c = i // 10 ; i -= c * 10
    d = i // 5 ; i -= d * 5
    e = i // 1 ; i -= e * 1
    print(b,c,d,e,end="\n")
        

        




       
            
    
    
    




