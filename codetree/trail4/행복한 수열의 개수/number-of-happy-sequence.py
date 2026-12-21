n, m = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]

#가장 최신값
happy_cnt=0
#현재값

#세로 검사 : y를 움직이고 x를 고정
for x in range(n) :
    cnt =1
    max_cnt = 1
    for y in range(1,n) :
        #이전값 (최신값)
        rec_val = grid[y-1][x]
        if grid[y][x] == rec_val :
            cnt+=1
        else :
            cnt=1
        max_cnt = max(cnt,max_cnt)
    if max_cnt >= m :
        happy_cnt+=1

for y in range(n) :
    cnt =1
    max_cnt=1
    for x in range(1,n) :
        #이전값 (최신값)
        rec_val = grid[y][x-1]
        if grid[y][x] == rec_val :
            cnt+=1
        else :
            cnt=1
        max_cnt= max(cnt,max_cnt)
    if max_cnt >= m :
        happy_cnt+=1

print(happy_cnt)


