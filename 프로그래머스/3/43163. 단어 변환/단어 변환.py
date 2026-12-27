from collections import deque

def nxt_list(s, check, check2):
    li = []
    
    for i in range(len(s)):
        tmp = []
        for j in range(1,26):
            c_num = ord(s[i]) + j
            if c_num > ord('z'):
                c_num = c_num%ord('z') + ord('a') - 1
            
            nxt = s[:i] + chr(c_num) + s[i+1:]
            
            if nxt in check:
                continue
            if nxt not in check2:
                continue
            
            li.append(nxt)
            
    return li

def solution(begin, target, words):
    answer = 0
    check = set()
    check2 = set(words)
    
    q = deque()
    q.append(begin)
    check.add(begin)
    
    while q :
        si = len(q)
        answer += 1
        for i in range(si):
            cur = q.popleft()
            nxt_li = nxt_list(cur, check, check2)
            
            for nxt in nxt_li:
                if nxt == target:
                    return answer
                check.add(nxt)
                q.append(nxt)
            
    return 0