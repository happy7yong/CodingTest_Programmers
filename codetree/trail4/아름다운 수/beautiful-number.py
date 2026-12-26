n = int(input())

arr = []
answer = []

#먼저 모든 수열을 만들고, 해당 수열이 아름다운 숫자인지 확인한다.

#아름다운 숫자인가? 아름다운 숫자가 맞음 -> return True 아니면 return False
def beauty(ele) :
    cur_idx = 0 
    plg = True

    while cur_idx < len(ele) :
        cur_val = ele[cur_idx]
        
        #검사에 필요한 충분한 조건인가?
        if cur_val > len(ele)-cur_idx:
            return False

        for i in range(cur_val) :
            if ele[cur_idx+i] != cur_val :
                return False
        
        cur_idx += cur_val
    
    return True


def choose(depth) :
    if depth == n :
        ele = arr[:]
        if beauty(ele) :
            answer.append(ele)
        return
    
    for i in range(1,5) :
        arr.append(i)
        choose(depth+1)
        arr.pop()



choose(0)
print(len(answer))