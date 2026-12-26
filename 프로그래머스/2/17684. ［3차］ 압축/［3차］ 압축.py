from collections import OrderedDict, deque

def solution(msg):
    msg = msg + '\n'
    answer = []
    A = ord('A')
    d = OrderedDict()
    
    for i in range(26):
        d[chr(A+i)] = i+1

    li = []
    idx = 27
    
    for c in msg:
        li.append(c)
        s = ''.join(li)
        if s in d:
            continue
        
        d[s] = idx
        idx+=1
        
        answer.append(d[s[:-1]])
        li.clear()
        li.append(c)
        
        
    # li.clear()
    
    # print(d)
    
    # for c in msg:
    #     li.append(c)
    #     s = ''.join(li)
    #     if s in d:
    #         continue
    #     answer.append(d[s[:-2]])
    #     li.clear()
    #     li.append(c)
        
    
    
    return answer