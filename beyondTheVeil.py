import time
import sys


#Main Variables
hero_name = ''
hero_response_ =""
#Main Functions
def type_story_text(text):
    for i in text :
        sys.stdout.write(i)
        sys.stdout.flush()
        time.sleep(0.05)

    time.sleep(2)
    return text 



def dialogue( person , dialogue_text):
     print(f"{person} : " , end="")
     type_story_text(dialogue_text + "\n")
     time.sleep(1)

def hero_response( speaker, choice1 , choice2 , choice3 ):
     global hero_name , hero_response_
     print(f"""Your Response 
     1.{choice1}
     2.{choice2}
     3.{choice3}""")
     while True :
                      try :
                           user_input = int(input(" "))
                           if user_input == 1:
                             dialogue(hero_name ,choice1)
                             hero_response_ = 1
                             return 
                             
                           elif user_input == 2:
                                dialogue(hero_name,choice2)
                                hero_response_ = 2
                                return 
     
                           elif user_input == 3:
                                dialogue(hero_name,choice3)
                                hero_response_ = 3
                                return 
     
                           else :
                                print(f"{speaker}: That doesn’t make much sense. Pick your words .")
                                
                      except ValueError :
                           print(f"{speaker}: That doesn’t make much sense. Pick your words .")
                           

def game_characters_response( speaker , response1 , response2 , response3):
      global hero_response_
      if hero_response_ == 1 :
            dialogue(speaker , response1) 
      elif hero_response_ == 2 :
            dialogue(speaker , response2)
      elif hero_response_ == 3 :
            dialogue(speaker , response3)  
      




def starting_menu():
     global hero_name
     if hero_name =='':
          type_story_text("Hi , You're New here ")
          type_story_text('Please tell us your name , Hero')
          hero_name = input("   : ")
          while True :
                    try : 
                        type_story_text(f"Choose what you want to do , {hero_name} \t")
                        print(""" 1. Start your adventure   2. Leave""")
                        user_input = int(input(""))
                        if  user_input == 1:
                             type_story_text("Starting your Adventure...")
                             act1()
                        elif user_input == 2:
                             type_story_text("Leaving..")
                             sys.exit()
                        else :
                             print(f"{hero_name} , Please enter 1 or 2")

                    except  ValueError:
                        print(f"{hero_name} , Please enter 1 or 2")




def act1():
      print("                               Act 1                                        ")
      type_story_text("An Ordinary Day\n")
      time.sleep(5)
      type_story_text("The sun is slowly setting beyond the hills. Having had a hard day, you arrive home to Elena. At last, everything seems to be alright.\n")
      time.sleep(2)
      type_story_text("You sit beside Elena near the fireplace. She's been unusually quiet, turning a small flower between her fingers. There's something in her stillness that feels different")
      time.sleep(1)
      dialogue("Elena" , "Do you ever have days when you don't really feel like doing anything?")
      hero_response("Elena" , "Everyone has days like that." , "Is something bothering you?" , "You've been rather quiet lately.")
      dialogue("Elena" , "I suppose. It's just... lately, everything feels a little harder than it should. Even the things I usually enjoy.")
      type_story_text("She looks down at the flower in her hands. It's as if she's studying it intently, searching for something in its petals.")
      time.sleep(1)
      dialogue("Elena" , "I used to love walking through the village in the morning. Now, some days, I can barely find the motivation to leave the house.")
      hero_response()
      dialogue("Elena" , " You know, I've been thinking about something today.")
      hero_response("Elena" , "What's it?" , "Should I be worried?" , "You always have something on your mind")
      dialogue("Elena" , "Not a bad thing, I assure you. I was just thinking how things could be like a year from now.")
      hero_response("Elena" , "Hopefully, we'll be somewhere better." , "I haven't really thought that far ahead." , "As long as we are together, I don't care.")
      dialogue("Elena" , "I suppose none of us really knows what the future holds. I just hope things don't change too much")
      time.sleep(1)
      type_story_text("She stops for a moment, gazing at the window\n")
      time.sleep(1)
      dialogue("Elena" , "Sometimes I wish things could stay just like this. No worries, no troubles. Just the two of us.")
      hero_response("Elena" , " We have enough time ahead of us." , "What made you think that?" , "Don't tell me you're getting sentimental")
      dialogue("Elena" , "Look, I don't know. I've just been thinking about what comes next, you know? Things change so fast. It's mad, really.")
      dialogue("Elena" , "Anyway, it's late now. We should probably sleep")
      hero_response("Elena" , "Yeah. Long day, that's for sure." , "Can we stay up just a bit longer?" , "Night , Elena")
      game_characters_response("Elena" , "Tell me about it. Let's get some rest then." , "Fine. A little longer. Don't come complaining to me when you're shattered tomorrow though." , "Night. Rest well.")
      type_story_text("""You both head off to bed. The fire starts dying down, bit by bit. Quiet settles over the house, thick and heavy. It's not long before you're out cold, sleeping deeply.""")
















               
def the_forgotten_village():
            global hero_name , hero_response_
            type_story_text('''As you enter the Village you will notice some of the locals stopping to look at you. One of the older members of the village will come up to you and look at you inquisitively.
''')
            time.sleep(3)
            dialogue("Edmund" , '''Hmmm, a stranger! I don’t think I’ve met you before around here. What’s your name?''')
            hero_response("Edmund" , f"My name is {hero_name}." , "What's it to you" ,"Just call me a traveller" )
            game_characters_response("Edmund" ,f"Delighted to meet you, {hero_name}. My name is Edmund. Welcome to our village." , "Well, someone's got a grumpy attitude. I was just being polite, stranger." , "You're a traveler, huh? Well, we don't see too many travelers around here. What brings you to our humble village?")
            type_story_text("Edmund strokes his grey beard, looking you over for a moment before continuing.")
            dialogue("Edmund" , '''Now tell me, where did you come from? There aren't many people who travel from beyond the northern roads.''')
            hero_response("Edmund" , "I am from the southern lands" , " I came from another village." , "I would rather not say.")
            game_characters_response("Edmund" , "From the southern lands? It seems like you have walked a long way to reach us." , " I understand. There are many villages in this world, even though I haven't been to many of them." , "Suit yourself, stranger. It is your choice.")
            dialogue("Edmund" , "So, what are you doing here? Are you looking for someone?")
            hero_response("Edmund" , "Yes, I am searching for a loved one." , "I am just passing through." , "It's none of your business")
            game_characters_response("Edmund", " A loved one? Oh, I am sorry to hear that. Maybe someone in the village knows about him or her." , "Passing through, huh? Well, go on then. Although, it would be better to rest for a while before leaving." , "Calm down! I was only curious." )
            type_story_text("Edmund nods slowly. Before he can ask another question, a woman approaches from behind, carrying a small basket.")
            type_story_text("The woman places a hand on Edmund's shoulder, giving him a disapproving look.")
            time.sleep(2)
            dialogue("Martha" , "Leave the poor traveller alone, Edmund! Why do you have to interrogate everyone who enters our village?")
            dialogue("Edmund" , "I am just asking questions, Martha! People do not travel such a long way for nothing.")
            dialogue("Martha" , "Don't pay him any attention. You are always welcome in our village, traveller. There is an inn near the square, where you may rest.")
            type_story_text("She gestures towards the village square, where a few merchants are closing their stalls as the afternoon draws to an end.")
            time.sleep(1)
            dialogue("Edmund" , "That's right, but take my advice: the roads beyond our walls are dangerous. It is best not to wander there at night.")
            time.sleep(2)
            type_story_text("The two villagers return to their business, leaving you standing in the middle of the square. The distant sound of a blacksmith's hammer echoes through the village, while the evening wind sweeps across the narrow streets.")
            time.sleep(3)
starting_menu()

