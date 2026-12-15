def solution(s):
    answer = []
    flag = True
    
    for c in s:
        if c.isspace():
            flag = True
            answer.append(c)
            continue
        
        if flag:
            answer.append(c.upper())
            flag = False
            continue
            
        answer.append(c.lower())
        
    return ''.join(answer)