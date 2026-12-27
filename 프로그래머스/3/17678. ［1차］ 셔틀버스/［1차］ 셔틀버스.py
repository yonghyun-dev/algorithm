from collections import deque

def nxt_time(cur, t):
    h = int(cur.split(':')[0])
    m = int(cur.split(':')[1])
    
    m += t
    h += m // 60
    m = m % 60
    
    str_h = str(h) if len(str(h)) > 1 else '0'+str(h)
    str_m = str(m) if len(str(m)) > 1 else '0' + str(m)
    return str_h + ':' + str_m

def time_cal(cur):
    h = int(cur.split(':')[0])
    m = int(cur.split(':')[1])
    
    m -= 1
    if m < 0 :
        m += 60
        h -= 1
    
    str_h = str(h) if len(str(h)) > 1 else '0'+str(h)
    str_m = str(m) if len(str(m)) > 1 else '0' + str(m)
    return str_h + ':' + str_m

def solution(n, t, m, timetable):
    answer = ''
    timetable.sort()
    timetable = deque(timetable)
    
    cur = "09:00"
    
    for i in range(n):
        # 마지막 셔틀 운행
        if i == n - 1:
            # 대기 중인 인원
            waiting = deque()
            while timetable and timetable[0] <= cur:
                waiting.append(timetable.popleft())
            
            # 대기 중인 인원이 셔틀에 탈 수 있는 시간 보다 적으면 출발 시간이 정답
            if len(waiting) < m:
                return cur
            
            tmp_m = m
            while tmp_m > 1:
                waiting.popleft()
                tmp_m-=1
            
            return time_cal(waiting[0])
            
            pass
        
        # 승객을 태우고 떠남
        tmp_m = m
        while tmp_m > 0 and timetable and timetable[0] <= cur:
            tmp_m-=1
            timetable.popleft()
        
        cur = nxt_time(cur, t)
        
        
    
    return answer