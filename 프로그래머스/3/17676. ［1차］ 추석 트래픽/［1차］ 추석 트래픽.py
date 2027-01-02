def solution(lines):
    answer = 0
    li = []
    
    
    for line in lines:
        day, time, T = line.split(' ')
        h, m, s, ms = map(int, time.replace('.',':').split(':'))
        duration = 0
        
        T = T[:-1]
        if '.' in T:
            T, TT = map(int, T.split('.'))
            duration = T*1000 + TT
        else:
            duration = int(T)*1000
            
        
        
        et = h*60*60*1000 + m*60*1000 + s*1000 + ms
        st = et - duration + 1
        
        li.append((st,et))
        
    for _, end in li:
        count = 0
        for st, et in li:
            if st - 999 <= end <= et:
                count += 1
                
        answer = max(answer, count)
        
    return answer