k, n = map(int, input().split())

arr = []

# #3개의 숫자중 2개 뽑기
# for i in range(1,k+1) :
#     for j in range(1,k+1) :
#         arr.append((i,j))

# for -> 각 자리의 숫자를 1~k숫자를 선택한다는 행위가 반복 > 함수만들기

def choose(depth):
    if depth == n :
        print(*arr)
        return 

    for i in range(1,k+1) :
        arr.append(i)
        choose(depth+1)
        arr.pop()

choose(0)



