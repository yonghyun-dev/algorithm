from collections import Counter

def solution(k, tangerine):
    memo = Counter(tangerine)
    answer = 0
    
    for i in sorted(memo.values(), reverse = True):
        k -= i
        answer +=1
        
        if k <= 0:
            break
    
    
    return answer