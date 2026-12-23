n, m = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]

dx = [0,0,1,-1,1,-1,1,-1]
dy = [1,-1,1,-1,-1,1,0,0]


def search_i(cur_i) :
    for x in range(n) :
        for y in range(n) :
            if cur_i == grid[y][x] :
                return y,x

#그리드 요소에 있는 1부터 16까지 돌리기 n*n이니까 
for _ in range(m) :
    for cur_i in range(1,n*n+1) :
        #cur_i를 그리드 안에서 찾고 현재 위치 반환
        cur_y,cur_x = search_i(cur_i)

        max_v = 0 
        max_p = 0
        #현재 위치와 주변8개의 곳 중 최대값과 최댓값 위치 찾기
        for y,x in zip(dy,dx) :
            ny = cur_y+y
            nx = cur_x+x
            if 0 <= ny < n and 0 <= nx < n :
                #범위 안에 있을때 최댓값이 인지 확인하기.
                if max_v < grid[ny][nx] :
                    max_v = max(max_v,grid[ny][nx])
                    max_p = (ny,nx)
        max_ny,max_nx = max_p
        #끝난 후에 현재 위치와 최댓값 위치 변경하기
        grid[cur_y][cur_x],grid[max_ny][max_nx]=grid[max_ny][max_nx],grid[cur_y][cur_x]
                

for row in grid :          
    print(*row)



