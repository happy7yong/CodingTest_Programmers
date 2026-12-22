n, m, t = map(int, input().split())

# Create n x n grid
a = [list(map(int, input().split())) for _ in range(n)]

a_a = [[0]*n for _ in range(n)] #구슬위치를 알수있는 추적 배열

# Get m marble positions
marbles = [tuple(map(int, input().split())) for _ in range(m)]
marbles = [(y - 1, x - 1) for y, x in marbles]
r = [pos[0] for pos in marbles] # y좌표
c = [pos[1] for pos in marbles] # x좌표



dx = [0,0,-1,1]
dy = [-1,1,0,0]

cnt = 0

# Please write your code here.
#구슬이 상하좌우 중 가장 큰 값으로 이동
#반복 조건 : 충돌하기 전까지 반복
for _ in range(t) :
    #해당 위치에 구슬위치를 파악하는 배열
    a_a = [[0]*n for _ in range(n)]

    cnt += 1
    for cur_y,cur_x in marbles :
        max_int = 0
        for y,x in zip(dy,dx) :
            nx,ny = cur_x+x,cur_y+y
            if 0 <= ny < n and  0 <= nx < n :
                if max_int < a[ny][nx] :
                    max_int = a[ny][nx]
                    #위치 저장
                    max_p = (ny,nx)
        #구슬 현재 위치에서 최고 위치로 이동.   
        max_y,max_x = max_p
        a_a[max_y][max_x] += 1

    #위치당 구슬의 갯수가 1인 것만 이동 > 충돌은 다음세계선으로 이동하지 못함
    marbles = []
    for y in range(n) :
        for x in range(n) :
            if a_a[y][x] == 1 :
                marbles.append((y,x))



print(len(marbles))
            
