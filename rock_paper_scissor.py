def bo3_play():
    your_score=0
    computer_score=0
    bo3=random.choice(["savage_bot/bo3_1.mp3","savage_bot/bo3_2.mp3"])
    lose=random.choice(["savage_bot/lose1.mp3","savage_bot/lose2.mp3","savage_bot/lose3.mp3","savage_bot/lose4.mp3"])
    tie=random.choice(["savage_bot/tie1.mp3","savage_bot/tie2.mp3"])
    win=random.choice(["savage_bot/win1.mp3","savage_bot/win2.mp3","savage_bot/win3.mp3","savage_bot/win4.mp3"])
    w = 0
    l = 0
    for i in range(3):
        computer = random.choice([-1,0,1])
        choose = input("Make Your Choice:").lower()
        you = your_choice[choose]
        if you==computer:
            pass
        if you==1 and computer==0:
            computer_score += 1
        elif you==1 and computer==-1:
            your_score += 1
        elif you==-1 and computer==0:
            your_score += 1
        elif you==-1 and computer==1:
            computer_score += 1
        elif you==0 and computer==-1:
            computer_score += 1
        elif you==0 and computer==1:
            your_score += 1
        print(f"your choice: {choice[you]}")
        print(f"computer choice: {choice[computer]}\n")
        print(f"""your score = {your_score}
computer score = {computer_score}\n""")
    if  your_score>computer_score:
        print("You Win!!")
        w += 1
    elif your_score<computer_score:
        print("You Lose!!")
        l += 1
    else:
        print("Draw!!")
    if w>0:
        playsound(win)
    elif l>0:
        playsound(lose)
    elif w == 0 and l == 0:
        playsound(tie)
    again=input("""Press Enter to play again:
"exit" to exit the game:""").lower()
    if again == "":
    
        bo3_play()

    elif again == "exit":
        pass

def classic_play():
    lose=random.choice(["savage_bot/lose1.mp3","savage_bot/lose2.mp3","savage_bot/lose3.mp3","savage_bot/lose4.mp3"])
    tie=random.choice(["savage_bot/tie1.mp3","savage_bot/tie2.mp3"])
    win=random.choice(["savage_bot/win1.mp3","savage_bot/win2.mp3","savage_bot/win3.mp3","savage_bot/win4.mp3"])
    classic=random.choice(["savage_bot/classic1.mp3","savage_bot/classic2.mp3"])
    w = 0
    l = 0
    
    
    computer = random.choice([-1,0,1])
    choose = input("Make Your Choice:").lower()
    you = your_choice[choose]
    if you==computer:
        print("Draw!!\n")
    if you==1 and computer==0:
        print("you lose!!\n")
        l += 1
    elif you==1 and computer==-1:
        print("you win!!\n")
        w += 1
    if you==-1 and computer==0:
        print("you win!!\n")
        w += 1
    elif you==-1 and computer==1:
        print("you lose!!\n")
        l += 1
    if you==0 and computer==-1:
        print("you lose!!\n")
        l += 1
    elif you==0 and computer==1:
        print("you win!!\n")
        w += 1
    
    print(f"your choice: {choice[you]}")
    print(f"computer choice: {choice[computer]}\n")
    if w>0:
        playsound(win)
    elif l>0:
        playsound(lose)
    elif w == 0 and l == 0:
        playsound(tie)
    again=input("""Press Enter to play again:
"exit" to exit the game:""").lower()
    if again == "":
        
        classic_play()

    elif again == "exit":
        pass



'''
rock=1
paper=0
scissor=-1
'''
from playsound3 import playsound
import random


your_choice={"r":1,"p":0,"s":-1}
choice={1 : "Rock", 0 : "Paper" , -1 : "Scissor"}

start=random.choice(["savage_bot/start1.mp3","savage_bot/start2.mp3","savage_bot/start3.mp3"])
l_streak=random.choice(["savage_bot/l_streak.mp3","savage_bot/l_streak2.mp3"])

rand=random.choice(["savage_bot/rand1.mp3","savage_bot/rand2.mp3"])
w_streak=random.choice(["savage_bot/w_streak.mp3"])


print("""1.PLAY
2.RULES""")
game=int(input(""))
if game==1:
    playsound(start)
   
    print("""1.CLASSIC
2.BEST OF THREE
""")

    mode=int(input(""))
    if mode==1:
        playsound(random.choice(["savage_bot/classic1.mp3","savage_bot/classic2.mp3"]))
        classic_play()
    elif mode==2:
        playsound(random.choice(["savage_bot/bo3_1.mp3","savage_bot/bo3_2.mp3"]))
        bo3_play()
    

else:
    print("""Rules:
- Press r for Rock
- Press p for Paper
- Press s for Scissor
- Rock beats Scissor
- Scissor beats Paper
- Paper beats Rock
- Matching choices result in a draw
""")
       
