from collections import deque

def solution(s):
    s1 = s[1:-1]
    # print(s1)
    
    li = []
    li2 = []
    li3 = []
    
    for c in s1:
        if c == '{':
            continue
        if c == '}':
            li2.append(''.join(li3))
            li.append(li2)
            li2 = []
            li3 = []
            continue
        if c == ',':
            if not li3:
                continue
            li2.append(''.join(li3))
            li3 = []
            continue
            
        li3.append(c)
    
    li.sort(key=len)
    
    answer = []
    check = set()
    
    for tmp in li:
        for num in tmp:
            if int(num) in check:
                continue
            check.add(int(num))
            answer.append(int(num))
            

    return answer