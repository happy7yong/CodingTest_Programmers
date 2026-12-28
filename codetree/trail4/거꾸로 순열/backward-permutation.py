n = int(input())

arr = []



def choose(depth) :
    if depth == n :
        print(*arr)
        return

    for i in range(n,0,-1) :
        if i in arr :
            continue
        arr.append(i)
        choose(depth+1)
        arr.pop()

choose(0)
