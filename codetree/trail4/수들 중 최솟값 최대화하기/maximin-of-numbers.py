n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]

#최솟값이 최대가 되도록 
arr_x = []

max_v = 0

def sum(y) :
    arr = []

    for y,x in enumerate(arr_x) :
        arr.append(grid[y][x])
    
    return min(arr)


def choose(y) :
    global max_v

    if y == n :
        #최솟값 최대화
        max_v=max(max_v,sum(y))
        return

    for x in range(n) :
        if x in arr_x :
            continue
        arr_x.append(x)
        choose(y+1)
        arr_x.pop()


choose(0)
print(max_v)


