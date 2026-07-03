import random
import time


#--dice roll--
def dice():
    roll=random.randint(1,6)
    return(roll)
 
 
 #---board-----
def board(user_pos,bot_pos):
    print("Actual user_pos is:-",user_pos,"\n","Actual bot_pos is:",bot_pos)
    print("========================================")
    print("\n")
    for i in range(100,90,-1):
        if(user_pos == i):
            print(" ","U","",end="")
        elif(bot_pos == i):
            print(" ","B","",end="")
        elif(user_pos == bot_pos):
            print(" UB",end="")
        else:
            print("",i,end=" ")
    print("\n")
    for i in range(81,91,1):
        if(user_pos == i):
            print("  ","U",end="")
        elif(bot_pos == i):
            print("  ","B",end="")
        elif(user_pos == bot_pos):
            print(" UB",end="")    
        else:    
            print(" ",i,end="")
    print("\n")
    for i in range(80,70,-1):
        if(user_pos == i):
            print("  ","U",end="")
        elif(bot_pos == i):
            print("  ","B",end="")
        elif(user_pos == bot_pos):
            print(" UB",end="")
        else:
            print(" ",i,end="")
    for i in range(71,80,-1):
        if(user_pos == i):
            print("  ","U",end="")
        elif(bot_pos == i):
            print("  ","B",end="")
        elif(user_pos == bot_pos):
            print(" UB",end="")
        else:
            print(f"  {i}",end="")
    print("\n")
    for i in range(61,71,1):
        if(user_pos == i):
            print("  ","U",end="")
        elif(bot_pos == i):
            print("  ","B",end="")
        elif(user_pos == bot_pos):
            print(" UB",end="")
        else:
            print(" ",i,end="")
    print("\n")
    for i in range(60,50,-1):
        if(user_pos == i):
            print("  ","U",end="")
        elif(bot_pos == i):
            print("  ","B",end="")
        elif(user_pos == bot_pos):
            print(" UB",end="")
        else:
            print(" ",i,end="")
    print("\n")
    for i in range(41,51,1):
        if(user_pos == i):
            print("  ","U",end="")
        elif(bot_pos == i):
            print("  ","B",end="")
        elif(user_pos == bot_pos):
            print(" UB",end="")
        else:
            print(" ",i,end="")
    print("\n")
    for i in range(40,30,-1):
        if(user_pos == i):
            print("  ","U",end="")
        elif(bot_pos == i):
            print("  ","B",end="")
        elif(user_pos == bot_pos):
            print(" UB",end="")
        else:
            print(" ",i,end="")
    print("\n")
    for i in range(21,31,1):
        if(user_pos == i):
            print("  ","U",end="")
        elif(bot_pos == i):
            print("  ","B",end="")
        elif(user_pos == bot_pos):
            print(" UB",end="")
        else:    
            print(f"  {i}",end="")
    print("\n")
    for i in range(20,10,-1):
        if(user_pos == i):
            print("  ","U",end="")
        elif(bot_pos == i):
            print("  ","B",end="")
        elif(user_pos == bot_pos):
            print(" UB",end="")
        else:        
            print(f"  {i}",end="")
    print("\n")
    for i in range(1,11,1):
        if(user_pos == i):
            print("  ","U",end="")
        elif(bot_pos == i):
            print("  ","B",end="")
        elif(user_pos == bot_pos):
            print(" UB",end="")   
        else:
            print(f"  {i} ",end="")
    print("\n")        
    print("=======================================")        
    print("\n")
     
  
  
 #----snake----
def snake(user_pos, bot_pos):

    snakes = {
        91:65,
        75:68,
        45:25,
        11:7,
        21:8,
        31: 3,
        55: 19,
        81: 60,
        99: 2
     }
    if user_pos in snakes:
        print("🐍 User bitten by snake!")
        user_pos = snakes[user_pos]
    if bot_pos in snakes:
        print("🐍 Bot bitten by snake!")
        bot_pos = snakes[bot_pos]
    return user_pos, bot_pos
    

def ladder(user_pos, bot_pos):
    
    ladder={
        9:32,
        14:88,
        40:80,
        85:92,
        54:64
     }    
    if user_pos in ladder:
        print("user got a ladder🪜")
        user_pos=ladder[user_pos]
    if bot_pos in ladder:
        print("bot got a ladder 🪜")
        bot_pos=ladder[bot_pos]
    return (user_pos,bot_pos)        
    

user_position=0
bot_position=0
print("========================================")
print("|            ⚔️ Welcome To⚔️             |")
print("|       Snake 🐍 and Ladder 🪜 Game     |")
print("========================================")
time.sleep(1)
print("Establishing Board")
time.sleep(1)
print("Establishing ladder🪜")
time.sleep(1)
print("Snakes are waking up 🐍")
time.sleep(1)
print("Allmost Done 👍🏻")
time.sleep(1)
print("⚔️ Battle Begins ⚔️")
time.sleep(1)

print("🐍:- Welcome User 👤")
start=int(input("🐍:-Want To Start The Game[Press 1] and  [For Exit] Press 2 :-" ))
if(start==1):
    while True:
        user=dice()
        bot=dice()
        print("----------------------------------------")
        input("For Rolling dice..[Press Enter]")
        print("User dice=",user)
        print("🤖:- rolling the dice")
        print("bot dice=",bot)
        print("\n")
        print("----------------------------------------")
        user_pos=user_position+user
        bot_pos=bot_position+bot
        print("\n")
        print("user_pos:-",user_pos)
        print("bot_pos:-",bot_pos)
        user_position+=user
        bot_position+=bot
        user_pos,bot_pos=ladder(user_pos,bot_pos)
        user_position=user_pos
        bot_position=bot_pos
        user_pos,bot_pos=snake(user_pos,bot_pos)
        user_position=user_pos
        bot_position=bot_pos
        postadd=board(user_pos,bot_pos)
        
        if(user_position>=100):
            print("  👑            ")
            print("==👤 USER WINS ==")
        elif(bot_position >=100):
            print("  👑            ")
            print("==🤖 BOT WINS==") 
            print(" ")
            print(" ")
            print(" ")
            print(" ")
            print(" ")
            print(" ")
            break   
        continue
else:
    print("Thank You For Using App🐍")        
    
    
    
    
    