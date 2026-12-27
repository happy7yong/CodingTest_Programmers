N, M = map(int, input().split())

arr = []
answer = []

#각 자리에 선택할 숫자 선택하기
def choose(depth,start) :
    if depth == M :
        answer.append(arr[:])
        return 

    for i in range(start, N+1) :
        arr.append(i)
        choose(depth+1, i+1) #자리 이동
        arr.pop()


choose(0,1)

for ele in answer :
    print(*ele)

