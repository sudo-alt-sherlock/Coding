# cook your dish here
t=int(input())
for i in range(t):
    n=int(input())
    s=input()
    dicti={
        "a":1,
        "b":1,
        "c":1,
        "d":1,
        "e":1,
        "f":1,
        "g":1,
        "h":1,
        "i":1,
        "j":1,
        "k":1,
        "l":1,
        "m":1,
        "n":1,
        "o":1,
        "p":1,
        "q":1,
        "r":1,
        "s":1,
        "t":1,
        "u":1,
        "v":1,
        "w":1,
        "x":1,
        "y":1,
        "z":1
    }
    l=[]
    j=0
    while j<len(s):
        if j+1 < len(s):
            if s[j]==s[j+1]:
                dicti[s[j]]+=2
                j+=2
            else:
                dicti[s[j]]=0
                j+=1
        else:
            dicti[s[j]]=0
            j+=1
    for key,value in dicti.items():
        if value%2==0 or value==0:
            pass
        else:
            l.append(key)
    for j in l:
        print(j,end="")
    print()