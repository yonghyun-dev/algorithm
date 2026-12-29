def solution(record):
    answer = []
    
    se = {}
    
    for re in record:
        li = re.split(' ')
        if len(li) == 2:
            continue
        
        if li[0] == "Enter":
            se[li[1]] = li[2]
                
        if li[0] == "Change":
            se[li[1]] = li[2]
        
    
    for re in record:
        li = re.split(' ')
        
        if li[0] == "Enter":
            answer.append(se[li[1]] + "님이 들어왔습니다.")
        
        if li[0] == "Leave":
            answer.append(se[li[1]] +"님이 나갔습니다.")
            
    return answer