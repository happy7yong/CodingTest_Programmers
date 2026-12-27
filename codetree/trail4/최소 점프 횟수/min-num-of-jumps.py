n = int(input())
num = list(map(int, input().split()))

#목표 : n도달하기
#각 행동 : 각 노드의 숫자만큼 가기 : 현재 노드에서 갈 수 있는 곳 까지 가기
#cur_idx
#cur_idx_max_val = num[cur_idx]
path = []
min_val = n

def node(cur_idx) :
    global min_val 

    #맨 끝에 도달하면 현재 경로 수 기억하기 
    if cur_idx >= n-1 :
        min_val = min(min_val,len(path))
        return 
    


    for i in range(1,num[cur_idx]+1) :
        path.append(cur_idx)
        node(cur_idx+i)
        path.pop()



node(0)

        #현재 위치가 아직 n일경우
if min_val == n :
    min_val = -1

print(min_val)