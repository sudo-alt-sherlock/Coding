# cook your dish here
t=int(input())
for i in range(t):
    n=int(input())
    l=list(map(int,input().split()))
    mini=min(l)
    price=0
    price+=mini
    l.remove(mini)
    for i in l:
        if mini*2<i:
            price+=(mini*2)
        else:
            price+=i
    print(price)