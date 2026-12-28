n = int(input())

#아직 선택하지 않은 숫자를 선택할 수 있도록
#순서 상관있다.

arr = []

def choose(depth) :
    if depth == n:
        print(*arr)
        return


    for i in range(1,n+1) :
        if i in arr :
            continue
        arr.append(i)
        choose(depth+1)
        arr.pop()


choose(0)


