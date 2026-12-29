# BROKENKEYS - Rating 1280

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Broken Keys

Chef's keyboard has $26$ keys, one for each lowercase letter from `a` to `z`. Some of the keys (possibly none) are **broken**. When a broken key is pressed, its letter is typed **twice** instead of once. All the other keys type their letter once, as usual.

Chef typed a string $S$ of length $N$ using this keyboard, without using backspace.

Find all the keys that **could** be broken.

### Input Format
- The first line of input will contain a single integer $T$, denoting the number of test cases.
- Each test case consists of two lines of input.
- The first line of each test case contains a single integer $N$ — the length of the string $S$.
- The second line contains the string $S$.
### Output Format

For each test case, output on a new line a string containing the letters of all the keys that could be broken, in **alphabetical order** and without spaces.

If no key could be broken, output an empty line.

### Constraints
- $1 \leq T \leq 100$
- $2 \leq N \leq 100$
- $S$ consists only of lowercase English letters.
### Sample 1:
Input
Output
```
2
5
aabbb
6
cheeff
```
```
acdefghijklmnopqrstuvwxyz
abdefgijklmnopqrstuvwxyz
```
### Explanation:

 **Test case $1$:** Chef could have pressed a broken key `a` once, and then a working key `b` three times. The key `b` can't be broken, since a broken key can't type exactly three letters `b` in a row. All the other keys were never pressed, so they could be broken too.

 **Test case $2$:** The letters `c` and `h` were typed only once, so these two keys can't be broken. The keys `e` and `f` could be broken.

## Solution

**Language:** Python  
**Runtime:** 0.01 s  
**Memory:** N/A  
**Submitted:** 2026-12-29T12:07:03.607Z  

```py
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
```

---

[View on CodeChef](https://www.codechef.com/problems/BROKENKEYS)