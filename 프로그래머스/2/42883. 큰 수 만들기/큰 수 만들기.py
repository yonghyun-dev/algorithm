def solution(number, k):
    li = []
    
    for c in number:
        if k == 0:
            li.append(int(c))
            continue
        # print(int(c))
        while li and k > 0 and li[-1] < int(c):
            li.pop()
            k-=1
        
        li.append(int(c))
        
    while k > 0:
        li.pop()
        k-=1
        
        
    return ''.join(map(str, li))