n, m, k = map(int, input().split())
nums = list(map(int, input().split()))

horse = [1]*k 
#말들의 현재 위치 0 0 0

max_cnt = 0

def horse_goal() :
    cnt = 0

    for ele in horse :
        if ele >= m :
            cnt+=1
    
    return cnt

 
#nums에 있는 숫자들을 선택해서 말에게 넣어줄꺼에요. (모두)
#depth는 움직일 숫자 : 2 4 2 4
def choose(depth) :
    global max_cnt

    if depth >= n :
        #이때 말들의 위치들을 모두 확인 하고
        max_cnt = max(max_cnt, horse_goal())
        return
    
    for i in range(k) :
        horse[i] += nums[depth]
        choose(depth+1)
        horse[i] -= nums[depth]

choose(0)

print(max_cnt)
