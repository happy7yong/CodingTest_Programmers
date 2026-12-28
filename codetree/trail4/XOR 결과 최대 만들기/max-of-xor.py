n, m = map(int, input().split())
A = list(map(int, input().split()))

arr = []
Max_val = 0

#XOR 결과를 반환하는 함수 
def XOR(arr) :
    sum = 0
    for ele in arr : 
        sum^=ele
    return sum

#start : N개 중에서 선택할 시작점
#depth : 현재 자릿수
def choose(depth,start) :
    global Max_val 

    if depth == m :#3자리까지 꽉차면 끝 : 이때 start는 6이니까 없겠군
        Max_val=max(XOR(arr),Max_val)
        return 
    #A중에서 선택
    for ele_idx in range(start,n) :
        arr.append(A[ele_idx])
        choose(depth+1,ele_idx+1)
        arr.pop()

choose(0,0)
print(Max_val)