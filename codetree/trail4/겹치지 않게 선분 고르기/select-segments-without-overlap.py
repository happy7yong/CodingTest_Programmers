n = int(input())
x1, x2 = [], []
select = []

max_v = 0

for _ in range(n):
    a, b = map(int, input().split())
    x1.append(a)
    x2.append(b)

#해당 배열안에 있는 점들이 모두 겹침 True 안겹침 False
def confirm(s,e) :
    for ele in select :
        sv,ev = ele
        if not ((ev < s) or (e < sv)) :
            return True
    
    return False


def choose(i) :
    global max_v

    if i == n :
        max_v = max(max_v,len(select[:]))
        return
    s=x1[i]
    e=x2[i]

    #만약 배열 안에서 겹치지 않을 경우 
    if not confirm(s,e) :
        #현재 선택을 포함시키고 세계선 만들기
        select.append((s,e))
        choose(i+1)
        select.pop()

    #현재 선택을 포함하지 않고 넣는 세계선 만듦
    choose(i+1)


choose(0)
print(max_v)