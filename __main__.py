import json
import sys
import random
import time
import Endings
import credits
import intro
import easter_egg
#MAKING SURE PYTHON SEARCHES IN THE RIGHT FOLDER TO FIND THE JSON FILE
#CHANGE THE NAME OF FILE IN SCENARIO PATH ACCORDING TO HARDNESS NEEDED
from pathlib import Path
main_dir = Path(__file__).resolve().parent
scenario_path = main_dir / "scenario_hard.json"
with open(scenario_path,encoding="utf-8") as json_file:
    data = json.load(json_file)
speed=1
#TITLE
intro.title()
#LOOP TO MAKE SURE USER INPUTS START AND THE GAME STARTS IF NOT IT GOES ON INFINITELY
t="True"
while t=="True":
    game_condition=input("TYPE 'START' TO START THE GAME: ").lower().strip()
    if game_condition =="start":
        t="False"
        breaker=0
    elif game_condition=="credits":
        breaker=1
        t="False"
    elif game_condition=="exit":
        breaker=2
        t="False"
    elif game_condition=="no":
        breaker=3
        t="False"
    elif game_condition=="easter":
        breaker=4
        t="False"
    else:
       print("Try again when ready")
#LOADING ANIMATION OR EXITING ANIMATION
if breaker==2:
    print("\rExiting game",end="",flush=True)
    for load in range(1,10):
        print("|"*load,end="",flush=True)
        time.sleep(0.9*speed/load)
    time.sleep(0.5*speed)   
    sys.exit()                                                          
else:
    print("Loading game ",end="",flush=True)
    for load in range(1,10):
        print("|"*load,end="",flush=True)
        time.sleep(0.9*speed/load)
    time.sleep(0.5*speed)
    print("\rWELCOME TO THE GAME!                                                                     ",end="\n\n",flush=True)
time.sleep(0.9*speed)
#CREDITS
if breaker==1:
    credits.credits_here()
    sys.exit()
#INTRO SCREENS
if breaker==0:
    intro.intro_1()
if breaker==3:
    intro.intro_2()
    print()
    time.sleep(0.5*speed)
    print(" you won the game by not playing it. You are a true legend. ")
    sys.exit()
##
if breaker==4:
    easter_egg.easter_egg1()
    sys.exit()
#USER CONFORMATION
game_start="False"
while game_start=="False":
    user_input=input("Type S to start: ").lower().strip()
    if user_input=="s":
        game_start="True"
    elif user_input=="exit":
        sys.exit()
    else:
        print("Either type 'exit' or 's' to proceed ")
print("\n\n")
time.sleep(0.5*speed)
#STORED DATA IN DICT AND LIST TO MAKE CODE CONCISE
player_stats={"M":40,"E":40,"P":40,"D":40}
years=0
option_marker=["0","(a)","(b)","(c)"]
option_value={"a":1,"b":2,"c":3}
key_full={'M':'Military','E':'Economy','P':'Public','D':'Diplomacy'}
end_message=[]
end_reason=[]
#MAIN GAME CODE 
while years<5 and breaker==0:
    for sits in data:
        situation=random.choice(list(data[sits].keys()))
        print("⬤",situation,end="\n\n")
        time.sleep(0.4*speed)
        print("#",data[sits][situation]["text"])
        print("--------------------------------")
        time.sleep(0.7*speed)
        for options in range(1,4):
            print(option_marker[options],data[sits][situation][str(options)]["text"])
            time.sleep(0.2*speed)
        print()
        choice_correct="False"
        while choice_correct=="False":
            choice=input("Enter your choice: ").lower().strip()
            print()
            if choice not in option_value:
                print("Invalid choice, please choose again.")
            else:
                choice_correct="True"
        for key in player_stats.keys():
            player_stats[key]+=data[sits][situation][str(option_value[choice])][key]
        for key in player_stats.keys():
            if player_stats[key]>=80:
                    player_stats[key]=80
        del data[sits][situation]
        time.sleep(0.5*speed)
    for types,values in player_stats.items():
        if values <= 0:
            end_message.append(types)
            end_reason.append(types)
            player_stats[types]=1
            years=13
    if years<=4 or years==13:
            print("Your ratings:","\n")
            for types,values in player_stats.items():
                print(key_full[types]," "*(10-len(key_full[types])),":","▎"*values)
                print("\n")
    print()
    if years==13:
        Endings.endscreen(end_message,end_reason)
    end_message=[]
    end_reason=[]
    years+=1
    time.sleep(1*speed)
    if years== 1:
        print(f"\n{years} year succesfully passed\n\n")
    elif years>1 and years<=4:
        print(f"\n{years} years succesfully passed\n\n")
    time.sleep(1*speed)
if years == 5:
    Endings.endscreen_2(player_stats)

    