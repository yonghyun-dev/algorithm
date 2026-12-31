from collections import deque

def solution(s):
    answer = 0
    dq = deque(s)
    
    n = len(s)
    
    for i in range(n):
        tmp_dq = dq.copy()
        stack = []
        
        while tmp_dq:
            c = tmp_dq.popleft()
            
            if not stack:
                stack.append(c)
                continue
            
            if c == ']' and stack[-1] == '[':
                stack.pop()
                continue
            
            if c == '}' and stack[-1] == '{':
                stack.pop()
                continue
            
            if c == ')' and stack[-1] == '(':
                stack.pop()
                continue
            
            stack.append(c)
        
        if not stack:
            answer+=1
            
        dq.append(dq.popleft())
            
        
    return answer