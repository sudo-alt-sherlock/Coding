# cook your dish here
g,r,t=map(int,input().split())
green=True
red=False
time=0
while time<=t:
    time = time+g
    green=True
    if t<time:
        break
    else:
        pass
    time = time + r
    red=True
    green=False
    if t<time:
        break
    else:
        pass
if green:
    print("green")
else:
    print("red")