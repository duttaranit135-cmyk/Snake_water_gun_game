import random

computer=random.choice([1,-1,0])

youstr=input("Enter your choice(Snake/Water/Gun): ")
youdist={
    "Snake":1,
    "Water":-1, 
    "Gun":0
}
reversedist={
    1:"Sake",
    -1:"Water",
    0:"Gun"
}
you=youdist[youstr]
print(f"you choice: {reversedist[you]}\ncomputer chose: {reversedist[computer]}")

if(computer==you):
    print("it draw") 
else:
    if(computer==1 and you==-1):
         print("Result: computer win")
    elif(computer==1 and you==0):
     print("Result: you win")
    elif(computer==-1 and you==0):
        print("Result: computer win")
    elif(computer==-1 and you==1):
        print("Result: you win")
    elif(computer==0 and you==1):
        print("Result: you win")
    elif(computer==0 and you==-1):
        print("Result: you win")
    else:
     print("something wrong!")
