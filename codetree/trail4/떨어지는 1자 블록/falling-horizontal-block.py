n, m, k = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]

cur_y = -1
plg = True

end_point = k+m-1

#어디까지 내려갈수있는지 확인하고, 놓을수있는 배치 좌표를 얻는다.
while True :
    ny = cur_y+1

    if not 0<= ny <n :
        break
    
    for nx in range(end_point-1,end_point-m-1,-1) :
        if grid[ny][nx] == 1:
            plg = False
    #ny가 범위 밖이면 끝남.
    #장애물 grid[ny][] == 1이면 끝남
    if plg :
        cur_y = ny
    else :
        break
 
for i in range(end_point-1,end_point-m-1,-1) :
    grid[cur_y][i] = 1


for row in grid :
    print(*row)