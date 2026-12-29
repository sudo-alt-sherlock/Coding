t=int(input())
for i in range(t):
    n=int(input())
    l=list(map(int,input().split()))
    cheapest=100
    price=0
    for i in range(len(l)):
        if cheapest>l[i]:
            cheapest=l[i]
            price+=cheapest
        else:
            price+=cheapest
    print(price)