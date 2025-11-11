import random

while True:
    x=random.randint(1,5)
    y=random.randint(1,5)
    choice=(input("Truth or Dare?(t or d): ")).lower()
    if (choice == "t"):
        if(x==1):
            a=input("What is the last time you lied?")
            A=input("Great. Do you want to play again?")
            if (A!="yes"):
                print("Thank you for playing!")
                break
        elif(x==2):
             b=input("When is the last time your hit someone?")
             B=input("Great. Do you want to play again?")
             if (B!="yes"):
                print("Thank you for playing!")
                break
        elif(x==3):
             c=input("Have you ever cheated on a test?")
             C=input("Great. Do you want to play again?")
             if (C!="yes"):
                print("Thank you for playing!")
                break
        elif(x==4):
             d=input("What is your biggest fear?")
             D=input("Great. Do you want to play again?")
             if (D!="yes"):
                print("Thank you for playing!")
                break
        elif(x==5):
             e=input("What is your most embarrassing moment?")
             E=input("Great. Do you want to play again?")
             if (E!="yes"):
                print("Thank you for playing!")
                break
    elif (choice=="d"):
        if(y==1):
            f=input("I dare you to sing a song in front of everyone!")
            F=input("Great. Do you want to play again?")
            if (F!="yes"):
                print("Thank you for playing!")
                break
        elif(y==2):
            g=input("I dare you to do 10 push-ups!")
            G=input("Great. Do you want to play again?")
            if (G!="yes"):
                print("Thank you for playing!")
                break
        elif(y==3):
            h=input("I dare you to dance like no one is watching!")
            H=input("Great. Do you want to play again?")
            if (H!="yes"):
                print("Thank you for playing!")
                break
        elif(y==4):
            i=input("I dare you to tell a joke that makes everyone laugh!")
            I=input("Great. Do you want to play again?")
            if (I!="yes"):
                print("Thank you for playing!")
                break
        elif(y==5):
            j=input("I dare you to wear your clothes backward for the next hour!")
            J=input("Great. Do you want to play again?")
            if (J!="yes"):
                print("Thank you for playing!")
                break
    else:
        print("Invalid choice. Please choose 'Truth' or 'Dare'.")
        break