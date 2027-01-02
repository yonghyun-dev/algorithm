def solution(phone_book):
    phone_book.sort()
    li = list(dict.fromkeys([len(num) for num in phone_book]))
    li.sort()
    
    se = set()
    
    # print(li)
    for phone in phone_book:

        for num in li:
            if num > len(phone):
                break
            
            a = phone[:num]
            if a in se:
                return False

        if phone not in se:
            se.add(phone)
    return True