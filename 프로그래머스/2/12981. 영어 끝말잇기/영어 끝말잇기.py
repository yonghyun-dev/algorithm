def solution(n, words):
    answer = [0,0]

    # [실행] 버튼을 누르면 출력 값을 볼 수 있습니다.
#     print('Hello Python')
    
    turn = 1
    num = 2
    
    se = set()
    se.add(words[0])
    
    for i in range(1,len(words)):
        word1 = words[i-1]
        word2 = words[i]
        
        if word1[-1] != word2[0]:
            return [num, turn]
        
        if word2 in se:
            return [num, turn]
        
        se.add(words[i])
        num += 1
        
        if num > n:
            num = 1
            turn += 1
        
    

    return answer