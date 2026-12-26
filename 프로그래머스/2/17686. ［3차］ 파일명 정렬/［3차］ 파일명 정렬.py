def solution(files):
    answer = []
    
    li = []
    
    for i,file in enumerate(files):
        head = []
        number = []
        
        flag = False
        
        for c in file:
            if not c.isdigit():
                if flag:
                    break
                head.append(c)
                continue
            
            number.append(c)
            flag = True
            
        li.append([''.join(head).lower(), int(''.join(number)), i, file])
        
    li.sort()
    answer = [i[3] for i in li]
                
            
            
        
        
    return answer