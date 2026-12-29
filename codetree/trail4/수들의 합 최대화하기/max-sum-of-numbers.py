n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]

arr_x = []
max_val = 0
#arr에서 모두 더하기
def arrSum() :
    sum = 0

    for y,x in enumerate(arr_x) :
        sum+=grid[y][x]
    
    return sum


def choose(y) :
    global max_val

    if y == n :
        #도달하면 값을 result와 비교해서 
        max_val=max(max_val,arrSum()) 
        return
    
    for e in range(n) :
        if e in arr_x :
            continue
        arr_x.append(e)
        choose(y+1)
        arr_x.pop()

choose(0)
print(max_val)