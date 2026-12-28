def solution(numbers):
    phone = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
        [-1, 0, -1],
    ]

    # pos[숫자] = (행, 열)
    pos = {}
    for y, row in enumerate(phone):
        for x, num in enumerate(row):
            if num != -1:
                pos[num] = (y, x)

    def move(start, end):
        if start == end:
            return 1

        sy, sx = pos[start]
        ey, ex = pos[end]
        dy = abs(sy - ey)
        dx = abs(sx - ex)

        diagonal = min(dy, dx)
        straight = abs(dy - dx)
        return 3 * diagonal + 2 * straight

    weight = [[move(i, j) for j in range(10)] for i in range(10)]

    # dp[(왼손 위치, 오른손 위치)] = 지금까지의 최소 비용
    dp = {(4, 6): 0}
    inf = float("inf")

    for num in map(int, numbers):
        nxt_dp = {}

        for (left, right), cost in dp.items():
            # 오른손이 num에 없으면 왼손으로 누를 수 있음
            if num != right:
                state = (num, right)
                new_cost = cost + weight[left][num]
                nxt_dp[state] = min(nxt_dp.get(state, inf), new_cost)

            # 왼손이 num에 없으면 오른손으로 누를 수 있음
            if num != left:
                state = (left, num)
                new_cost = cost + weight[right][num]
                nxt_dp[state] = min(nxt_dp.get(state, inf), new_cost)

        dp = nxt_dp

    return min(dp.values())