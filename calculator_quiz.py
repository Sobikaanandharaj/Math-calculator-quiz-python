import random
import time
print("         Welcome To Math Calculator Quiz ")
print(".................................................... ")
print("Solve as many problems As you can including Modules")
print("Accuracy and speed are the keys to victory!")
print(".................................................... ")
print()
op=["+","-","*","/","%"]
stime=time.time()
for i in range(1,50):
    if time.time()-stime>=20:
        print("Time's Up!!")
        print("Your 30sec Are over")
        break
    a=random.randint(1,30)
    b=random.randint(1,30)
    ans=random.choice(op)
    if ans=="+":
        crt=a+b
    elif ans=="-":
        crt=a-b
    elif ans=="*":
        crt=a*b
    elif ans=="/":
        crt=int(a/b)
    else:
        crt=a%b
    print("Question :",i)
    
    try:
        re=int(input(f"What is {a} {ans} {b}  ? "))
        if re==crt:
            print("Your Answer is Correct")
            print()
        else:
            print("Your Answer is Incorrect")
            print(f"The correct Answer is {crt}")
            print()
    except ValueError:

        print("Invalid input.Please give a Number")
        print()
print("=========== Quiz is Ended ==============" )
 
