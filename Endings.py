import random
ending_messages = {
    'M': [
        "National security has left the chat.",
        "Your generals have scheduled a meeting. You're not invited.",
        "The military said, 'With all due respect, we're done here.'",
        "Turns out, peace through weakness wasn't the plan."
    ],

    'E': [
        "Congratulations! You've invented bankruptcy.",
        "The national treasury now contains one paperclip.",
        "Inflation is doing parkour. Your currency is disappearing.",
        "The Finance Minister has changed their name and moved abroad."
    ],

    'P': [
        "The citizens have united. Unfortunately, it's against you.",
        "Your approval rating is lower than your Wi-Fi signal.",
        "The public has requested a refund on your presidency.",
        "Your face is on every poster. None of them are flattering."
    ],

    'D': [
        "Every ambassador has left the group chat.",
        "Your country has been invited to exactly zero meetings.",
        "You've turned international relations into international avoidance.",
        "Your phone is on silent. So is the entire world."
    ]
}
key_full={'M':'Military','E':'Economy','P':'Public','D':'Diplomacy'}
#BAD ENDING
def endscreen(line_1,line_2):
    print(f"""    ┌──────────────────────────────────────────────────────────────────────┐ 
    │                                                                      │ 
    │                 ░█▀▀░█▀█░█▄█░█▀▀░░░█▀█░█░█░█▀▀░█▀▄                   │ 
    │                 ░█░█░█▀█░█░█░█▀▀░░░█░█░▀▄▀░█▀▀░█▀▄                   │ 
    │                 ░▀▀▀░▀░▀░▀░▀░▀▀▀░░░▀▀▀░░▀░░▀▀▀░▀░▀                   │ 
    │                                                                      │  
    └──────────────────────────────────────────────────────────────────────┘ """)
    print()
    for rep in range(len(line_1)):
        r=random.randint(0,3)
        print(" "*5,ending_messages[line_1[rep]][r],"\n")
    joined_line_2 = ", ".join([key_full[typ] for typ in line_2])
    print(" "*5,f"YOUR RATING FOR {joined_line_2} IS TOO LOW. BETTER LUCK NEXT TIME")
#GOOD ENDING
def endscreen_2(player_stats):
    exceptional=[]
    print("""  C)ccc   O)oooo  N)n   nn   G)gggg R)rrrrr    A)aa   T)tttttt  S)ssss   !)   !)  
 C)   cc O)    oo N)nn  nn  G)      R)    rr  A)  aa     T)    S)    ss !)11 !)11 
C)       O)    oo N) nn nn G)  ggg  R)  rrr  A)    aa    T)     S)ss    !)11 !)11 
C)       O)    oo N)  nnnn G)    gg R) rr    A)aaaaaa    T)         S)   !)   !)  
 C)   cc O)    oo N)   nnn  G)   gg R)   rr  A)    aa    T)    S)    ss           
  C)ccc   O)oooo  N)    nn   G)ggg  R)    rr A)    aa    T)     S)ssss   !)   !)  
                                                                                  
                                                                                  """)
    print(f'  {' '*5}CONGRATULATIONS! YOU HAVE SUCCESSFULLY COMPLETED YOUR 5 YEAR TERM AS "president". THANK YOU FOR PLAYING!')
    print(f"  {' '*5}YOUR FINAL RATINGS ARE AS FOLLOWS:")
    print(f"  {' '*5}MILITARY: {player_stats['M']}/80")
    print(f"  {' '*5}ECONOMY: {player_stats['E']}/80")
    print(f"  {' '*5}PUBLIC SUPPORT: {player_stats['P']}/80")
    print(f"  {' '*5}DIPLOMACY: {player_stats['D']}/80")
    for k, v in player_stats.items():
        if v >= 70:
            exceptional.append(key_full[k])
    if len(exceptional) > 0:
        print(f"  {' '*5}YOUR {', '.join(exceptional)} RATING(S) ARE EXCEPTIONAL! WELL DONE!")