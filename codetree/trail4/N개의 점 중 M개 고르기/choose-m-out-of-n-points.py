n, m = map(int, input().split())
points = [tuple(map(int, input().split())) for _ in range(n)]

arr = []
min_val = float('inf')

def uqdist(arr) :
    max_val = 0
    #m개의 요소 중 거리가 먼 두 점사이의 거리값이 최소가 되어야됨. 
    #거리가 먼 애들 찾음.
    for pointA in arr :
        for pointB in arr :
            a_p_x, a_p_y=pointA
            b_p_x, b_p_y=pointB
            dist = ((a_p_x - b_p_x) ** 2 + (a_p_y - b_p_y) ** 2)
            max_val = max(max_val, dist)
    
    #두 점을 받았고, 두 점의 사이의 거릿값을 반환
    return max_val

def choose(depth,start) :
    global min_val

    if depth == m :
        #모두 선택했으니, 유클리드 계산해서 가장 거리가 먼 두 점 사이의 거리값을 반환할거에요
        min_val = min(uqdist(arr),min_val)
        return

    #n개의 좌표를 선택할거에요
    for p_idx in range(start,n) :
        arr.append(points[p_idx])
        choose(depth+1,p_idx+1)
        arr.pop()

choose(0,0)
print(min_val)
