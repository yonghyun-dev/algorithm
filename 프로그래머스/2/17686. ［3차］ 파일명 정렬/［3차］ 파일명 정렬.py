def solution(files):
    l = []
    answer = []
    for i,file in enumerate(files):
        tmp = []
        flag = False
        
        head = []
        num = []
        tail = []
        
        idx = 0
        
        while idx < len(file) and not file[idx].isdigit():
            head.append(file[idx].lower())
            idx+=1
        while idx < len(file) and file[idx].isdigit():
            num.append(file[idx])
            idx+=1
        # while idx < len(file) and file:
        #     num.append(file[idx])
        #     idx+=1
        # print([''.join(head), int(''.join(num)), i])
        l.append([''.join(head), int(''.join(num)), i, file])
    
    l.sort()
    
    for file in l:
        answer.append(file[3])
        
    
    return answer

