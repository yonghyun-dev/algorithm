from collections import Counter

def solution(str1, str2):
    def count(s):
        s = s.lower()
        return Counter(
            s[i:i+2]
            for i in range(len(s)-1)
            if s[i:i+2].isalpha()
        )
    
    s1 = count(str1)
    s2 = count(str2)
    

    inter = sum((s1 & s2).values())
    su = sum((s1 | s2).values())
    
    if su == 0:
        return 65536
    
    return inter * 65536 // su