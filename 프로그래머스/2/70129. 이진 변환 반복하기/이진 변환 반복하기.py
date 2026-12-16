def solution(s):
    tmp = s
    c1, c2 = 0, 0
    
    while len(tmp) > 1:
        l = len(tmp)
        tmp_c = 0
        for c in tmp:
            if c == '0':
                tmp_c+=1
                
        c1 += 1
        c2 += tmp_c
        tmp = str(bin(l-tmp_c)[2:])
    
    return [c1, c2]