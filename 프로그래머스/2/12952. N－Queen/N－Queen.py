def check1(ch, i,j,n):
    a = i
    while a >= 0:
        if ch[a][j] == 1 and a != i:
            return False
        a-=1
        
    a = i
    while a < n:
        if ch[a][j] == 1 and a != i:
            return False
        a+=1
        
    a = j
    while a >= 0:
        if ch[i][a] == 1 and a != j:
            return False
        a-=1
    
    a = j
    while a < n:
        if ch[i][a] == 1 and a != j:
            return False
        a+=1
    return True

def check2(ch, i, j, n):
    a, b = i, j
    while a >= 0 and b >= 0:
        if ch[a][b] == 1 and a != i and b != j:
            return False
        a -= 1
        b -= 1
    
    a, b = i, j
    while a >= 0 and b < n :
        if ch[a][b] == 1 and a != i and b != j:
            return False
        a -= 1
        b += 1
        
    a, b = i,j
    while a < n and b >= 0:
        if ch[a][b] == 1  and a != i and b != j:
            return False
        a += 1
        b -= 1
    
    a, b = i,j
    while a < n and b < n :
        if ch[a][b] == 1 and a != i and b != j:
            return False
        a += 1
        b += 1
        
    return True

def back_tracking(ch,i,n):
    if i == n:
        return 1
    
    total = 0

    for j in range(0,n):
        if not(check1(ch,i,j,n) and check2(ch,i,j,n)):
            continue
            
        ch[i][j] = 1
        total += back_tracking(ch, i + 1, n)
        ch[i][j] = 0
    
    return total

def solution(n):
    ch = [[0] * n for _ in range(n)]
    
    answer = back_tracking(ch, 0, n)
    return answer