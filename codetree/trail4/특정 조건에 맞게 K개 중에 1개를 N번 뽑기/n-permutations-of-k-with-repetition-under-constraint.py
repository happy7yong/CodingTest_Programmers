k, n = map(int, input().split())

answer = []

#정수 하나를 n번 고르기. 1~2를 3번 고르기.
# for i in range(1,k+1) :
#     for j in range(1,k+1) :
#         for z in range(1,k+1) :
#             if j==z :
#                 break;
#             answer.append((i,j,z))

#for 의 역할 : 각 자릿수에서 숫자를 k 이하의 숫자중 하나 선택하기 (단, 3번 연속은 안됨.)

arr = []

#3번 연속이 되었나요?
def three(ele):
    for i in range(len(ele)-2) :
        #i부터 i+2까지 3 연속인지 확인한다.
        part = ele[i:i+3] 
        if part.count(ele[i]) == 3 :
            return True
    return False



def choose(depth) :
    #3번 연속 실행되었으면 안됨. 
    if three(arr) :
        return
    if depth == n :
        answer.append(arr[:])
        return
    
    for i in range(1,k+1) :
        arr.append(i)
        choose(depth+1)
        arr.pop()

choose(0)

for row in answer :
    print(*row)

    
