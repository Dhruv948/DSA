def pattern1(n):
    for i in range(0,n):
        for j in range(0,n):
            print("*",end="")
        print()

def pattern2(n):
    for i in range(0,n):
        for j in range(0,i+1):
            print("* ",end = "")
        print()

def pattern3(n):
    for i in range(1,n+1):
        for j in range(1,i+1):
            print(j,end="")
        print()

def pattern4(n):
    for i in range(1,n+1):
        for j in range(1,i+1):
            print(i,end="")
        print()

def pattern5(n):
    for i in range(1,n+1):
        for j in range(1,(n+2)-i):
            print("* ",end="")
        print()

def pattern6(n):
    for i in range(1,n+1):
        for j in range(1,(n+2)-i):
            print(j,end="")
        print()

def pattern7(n):
    for i in range(1,n+1):
        for j in range(1,(n+2)-i):
            print("* ",end="")
        print()

def pattern8(n):
    for i in range(0,n):
        #space
        for j in range(0,(n-i-1)+1):
            print(" ",end="")
        #star
        for j in range(0,(2*i)+1):
            print("*",end="")
        #space
        for j in range(0,(n-i-1)+1):
            print(" ",end="")
        print()

def pattern9(n):
    for i in range(0,n):
        #space
        for j in range(0,i):
            print(" ",end="")
        #star
        for j in range(0,2*n -(2*i+1)):
            print("*",end="")
        #space
        for j in range(0,i):
            print(" ",end="")
        print()

def pattern10(n):
    for i in range(1,(2*n-1)+1):
        star = i
        if i > n:
            star = 2*n - i
        for j in range(0,star):
            print("*",end="")
        print()

def pattern11(n):
    start = 1
    for i in range(1,n+1):
        for j in range(1,i+1):
            print(start,end="")
            start = 1 - start
        print()
         
def pattern12(n):
    start = 1
    for i in range(1,n+1):
        for j in range(1,i+1):
            print(start,end=" ")
            start += 1
        print()   
n = int(input("Enter a value: "))
pattern12(n)
