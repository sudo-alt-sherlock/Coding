# cook your dish here
t=int(input())
for i in range(t):
    n=int(input())
    s=input()
    score=0
    for j in range(len(s)):
        if j==0:
            if s[j]=="1":
                score+=1
        else:
            if s[j]=="1":
                if s[j-1]=="1":
                    score+=2
                else:
                    score+=1
    print(score)