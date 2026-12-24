def solution(s):
    answer = 0
    
    for i in range(len(s)):
        left,right = i-1,i+1
        cnt = 1
        
        while left >= 0 and right < len(s) and s[left] == s[right]:
            cnt+=2
            left-=1
            right+=1
        answer = max(cnt, answer)
        
        left, right = i, i+1
        cnt = 0
        
        while left >= 0 and right < len(s) and s[left] == s[right]:
            cnt+=2
            left-=1
            right+=1
        answer = max(cnt, answer)
        

    return answer