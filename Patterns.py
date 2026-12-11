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
# n = int(input("Enter a value: "))
# pattern12(n)

#Q)count digit
# num = int(input("Enter a value: "))
# count = 0
# while(num > 0):
#     num % 10
#     count+=1
#     num = int(num/10)
# print(count)

#Q)Reverse a number
# num = int(input("Enter a value: "))
# while(num > 0):
#     lastdigit = num % 10
#     print(lastdigit,end="")
#     num = int(num/10)

#2nd method
# num = int(input("Enter a value: "))
# revNum = 0
# while(num > 0):
#     lastdigit = num % 10
#     revNum = (revNum*10)+lastdigit
#     num = int(num/10)
# print(revNum)

#Q)Palindrome Number
# num = int(input("Enter a value: "))
# dup = num
# revNum = 0
# while(num > 0):
#     lastdigit = num % 10
#     revNum = (revNum*10)+lastdigit
#     num = int(num/10)
# if dup == revNum:
#     print("Yes")
# else:
#     print("No")

#Q)Amstrong Number 
# num = int(input("Enter a value: "))
# dup = num
# sum = 0
# while(num > 0):
#     lastdigit = num % 10
#     sum = sum + lastdigit**3
#     num = int(num/10)
# if dup == sum:
#     print("Yes")
# else:
#     print("No")

#Q)Print all divisors
# num = int(input("Enter a number: "))
# for i in range(1,num+1):
#     if num % i == 0:
#         print(i,end=",")

#Q)Prime numbers
# num = int(input("Enter a value: "))
# count = 0
# for i in range(num,0,-1):
#     if num % i == 0:
#         count += 1

# if count == 2:
#     print("Prime")
# else:
#     print("Not a prime")




















