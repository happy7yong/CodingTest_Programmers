n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]
r, c = map(int, input().split())
cur_y = r-1
cur_x = c-1

dx = [0,0,-1,1]
dy = [1,-1,0,0]

#r,c로 배열 선택하고 나서 그 선택한 value에 따라 터질 범위가 정해진다.
#터질때 : 상+dx*v 하+dx*v 좌 우로 0을 만든다.
#하나씩 당긴다. << 이게 관건인데
    #아래서부터 탐색
    #0일 경우에 cur_y-1에서 가져온다.
    #위에도 0일수도있기 때문에 cur_y는 채울 빈칸으로 고정하고 y를 -1해가면서 0이 아닐경우에, 채우고 0으로 바꾼다.


val = grid[cur_y][cur_x]

#grid 안에서 터트리기
for y,x in zip(dy,dx) :
    for i in range(val) :
        ny = cur_y+y*i
        nx = cur_x+x*i
        if 0<=ny<n and 0<=nx<n :
            grid[ny][nx] = 0

# #터진거 구경하기
# for row in grid:
#     print(*row)


#하나씩 당긴다. << 이게 관건인데
    #아래서부터 탐색
    #0일 경우에 cur_y-1에서 가져온다.
    #위에도 0일수도있기 때문에 cur_y는 채울 빈칸으로 고정하고 y를 -1해가면서 0이 아닐경우에, 채우고 0으로 바꾼다.

#아래줄부터 탐색
for cur_y in range(n-1,-1,-1) :
    for cur_x in range(n) :
        if grid[cur_y][cur_x] == 0 :
            #위에서 가져오는데, cur_y를 반복으로 -1하면서 0이 아닌 것을 찾는다.
            for ny in range(cur_y,-1,-1) :
                nx = cur_x
                if grid[ny][nx] != 0 :
                    #0이 아닌 요소를 찾았을때, 현재 위치값으로 가져오고, nynx의 값은 0으로 만든다.
                    #이후 break;
                    grid[cur_y][cur_x] = grid[ny][nx]
                    grid[ny][nx] = 0
                    break;
            #끝.

for row in grid:
    print(*row)

    
