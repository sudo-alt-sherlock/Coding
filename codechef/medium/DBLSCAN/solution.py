# cook your dish here
t=int(input())
for i in range(t):
    n,x=map(int,input().split())
    l=list(map(int,input().split()))
    summ=0
    for i in l:
        summ+=i
    diff=x-summ
    if diff in l:
        l.remove(diff)
    if diff in l:
        print("NO")
    else:
        print("YES")