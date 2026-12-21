def solution(s):
    answer = True
    li = []
    
    for c in s:
        if len(li) == 0 or c == '(':
            li.append(c)
            continue
        li.pop()
        
    return len(li) == 0