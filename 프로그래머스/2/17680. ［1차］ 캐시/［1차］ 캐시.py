from collections import OrderedDict

def solution(cacheSize, cities):
    d = OrderedDict()
    answer = 0
    
    for city in cities:
        if cacheSize == 0:
            answer += 5
            continue 
        if city.lower() in d:
            answer+=1
            d.move_to_end(city.lower())
            continue
            
        if len(d) == cacheSize:
            d.popitem(last=False)

        d[city.lower()] = None
        answer+=5

        

    return answer