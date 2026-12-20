def solution(s):
    tmp = list(map(int, s.split()))
    a = str(min(tmp)) + ' ' + str(max(tmp))
    return a