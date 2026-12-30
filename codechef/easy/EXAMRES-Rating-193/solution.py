# cook your dish here
a,b,c=map(int,input().split())
if a+b+c==120:
    if a>=35 and b>=35 and c>=35:
        print("PASS")
    else:
        print("FAIL")
else:
    print("FAIL")