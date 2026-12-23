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
     type_story_text(dialogue_text)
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
                             return 1
                             
                           elif user_input == 2:
                                dialogue(hero_name,choice2)
                                hero_response_ = 2
                                return 2
     
                           elif user_input == 3:
                                dialogue(hero_name,choice3)
                                hero_response_ = 3
                                return 3
     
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
      global hero_name
      print("                               Act 1                                        ")
      type_story_text("An Ordinary Day\n")
      time.sleep(5)
      type_story_text("The sun is slowly setting beyond the hills. Having had a hard day, you arrive home to Elena. At last, everything seems to be alright.\n")
      time.sleep(2)
      type_story_text("You sit beside Elena near the fireplace. She's been unusually quiet, turning a small flower between her fingers. There's something in her stillness that feels different\n")
      time.sleep(1)
      dialogue("Elena" , "Do you ever have days when you don't really feel like doing anything?")
      hero_response("Elena" , "Everyone has days like that." , "Is something bothering you?" , "You've been rather quiet lately.")
      dialogue("Elena" , "I suppose. It's just... lately, everything feels a little harder than it should. Even the things I usually enjoy.")
      type_story_text("She looks down at the flower in her hands. It's as if she's studying it intently, searching for something in its petals.\n")
      time.sleep(1)
      dialogue("Elena" , "I used to love walking through the village in the morning. Now, some days, I can barely find the motivation to leave the house.")
      hero_response("Elena" , "You could have told me." , "Perhaps you just need some rest.", "I wish I knew how to make things easier for you.")
      dialogue("Elena" , "I know. And I don't expect you to have all the answers. I don't even understand it myself, if I'm being honest.")
      time.sleep(1)
      type_story_text("She places the flower on the table. A faint smile crosses her face as she glances toward you.\n")
      time.sleep(3)
      dialogue("Elena" , "Don't look so worried. I'm still here, aren't I?")
      hero_response("Elena" , "Of course. I'm not going anywhere." , "You don't have to pretend everything is fine." , "I just want you to feel better.")
      dialogue("Elena" , "I know. And I'm glad I have you. I suppose I just needed someone to listen.")
      time.sleep(1)
      type_story_text("For a moment, there's silence between you both. Elena leans back in her chair, watching the fire dance. Its warmth fills the room.\n")
      time.sleep(3)
      dialogue("Elena" , " Do you remember when we first came to live here? I thought this little house would be the beginning of something wonderful.")
      time.sleep(1)
      type_story_text("She pauses. The fire crackles softly.\n")
      time.sleep(3)
      dialogue("Elena" , " I still hope it will be")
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
      type_story_text("""You both head off to bed. The fire starts dying down, bit by bit. Quiet settles over the house, thick and heavy. It's not long before you're out cold, sleeping deeply.\n""")
      time.sleep(10)
      type_story_text("It's around three in the morning. You're completely out, dead to the world in your bed. Then it happens. KRAAAKK!\n")
      dialogue(f"{hero_name}" , "What the hell was that?!")
      type_story_text("You jolt upright, heart pounding. Your mind's scrambling to process what you just heard.\n")
      dialogue(f"{hero_name}" , "Elena? You awake?")
      type_story_text("You look over at her side of the bed. Empty. Just rumpled sheets and pillows.\n")
      dialogue(f"{hero_name}" , "Elena...?")
      type_story_text("Grabbing your blanket, you swing your legs out and stand up. The room feels different now. Colder maybe.\n")
      dialogue(f"{hero_name}" , "Where'd she go? It's the middle of the night.")
      dialogue(f"{hero_name}" , "Elenaaa! Hello?!")
      type_story_text("Nothing comes back. Just silence. This weird, unsettling silence that seems to press against your ears.\n")
      type_story_text("What will you do?\n")
      while True :
            print("""1.Search Downstairs    2.Look outside through the window.""")
            try :
                  user_input = int(input())
                  if user_input == 1:
                        type_story_text("You slowly get out of bed. Making your way downstairs, the wooden steps creak beneath your feet as you carefully look around. The dark living room stretches out before you, shadows pooling in corners.\n")
                        dialogue(f"{hero_name}" , 'Elena? Are you down here?')
                        type_story_text("Looking around yields nothing. No sign of her anywhere\n")
                        dialogue(f"{hero_name}" , 'Where could she have gone?')
                        type_story_text("That's when you notice it. The front door. It's slightly open , and the kitchen lights are open\n")
                        pass


                  elif user_input == 2:
                        type_story_text("You slowly get out of bed. Making your way downstairs, the wooden steps creak beneath your feet as you carefully look around. The dark living room stretches out before you, shadows pooling in corners.\n")
                        type_story_text("The front door appears to be slightly open.\n")
                        dialogue(f"{hero_name}" , "That's strange... Did Elena go outside?")
                        type_story_text("You leave the bedroom quickly, heading downstairs. The living room greets you with emptiness. You notice the front door. Still slightly open.\n")
                        pass

                  else :
                       print('Please chooose a number between 1 and 2')

            except ValueError :
                  print('Please chooose a number between 1 and 2')

            type_story_text("What will you do?\n")
            print("1. Step outside and look around.     2. Check the kitchen.")
            try :
                        user_input2 = int(input())
                        if user_input2 == 1:
                                 type_story_text("You open the front door carefully and step outside. Cold night air brushes against your face. You look towards the road, then at the surrounding houses.\n")
                                 dialogue(f"{hero_name}" , "Elena! Are you out here?!")
                                 type_story_text("Nothing. No response comes\n")
                                 type_story_text("You walk further, looking around the nearby area. Still nothing. No sign of her.\n")
                                 dialogue(f"{hero_name}" , "Where could she possibly have gone?")
                                 type_story_text("Outside's a dead end. You head back inside to check the kitchen instead\n")
                                 pass
                            


                        elif user_input == 2:
                              pass
                       

                        else :
                            print('Please chooose a number between 1 and 2')

            except ValueError :
                        print('Please chooose a number between 1 and 2')

            type_story_text("You make your way towards the kitchen. Elena might be there, you think.\n")
            dialogue(f"{hero_name}", "Elena? Are you in here?")
            type_story_text("The room's empty. You look around carefully, but there's nothing.\n")
            type_story_text("You notice one of the kitchen drawers has been left open, with a few utensils scattered across the counter..\n")
            dialogue(hero_name , "What happened here...?")
            type_story_text("You step closer to examine it.")
            type_story_text("KRRRAAAACK!")
            type_story_text("A sudden blow strikes the back of your head before you can react. Your vision blurs immediately. You stumble forward, struggling to stay conscious. Everything's fading now. The room slowly disappears into darkness.")
            type_story_text("Everything goes black...")
            fading_memory1()
            
def fading_memory1():
      global hero_name
      print("\n Fading Memories I \n")
      type_story_text("The Day We Met\n")
      type_story_text("Darkness.\n")
      type_story_text("You hear birds. Somewhere off in the distance, their singing drifts through the air. Then comes a breeze. It's gentle against your skin. \n")
      type_story_text("Light breaks through. Slowly at first. The darkness gives way and suddenly you're standing somewhere you recognise. Wooden houses surround you. The streets are cobblestone, narrow, winding between buildings. Ashbourne. That's where you are.\n")
      type_story_text("Except it's not quite right. The buildings seem newer than you remember them. Streets busier. The people passing by have faces you don't know.\n")
      type_story_text("You look at your hands. For just a moment, nothing makes sense. Where am I? How did I get here?\n")
      type_story_text("A voice cuts through your confusion.\n")
      dialogue("Lady", "Oh, come on! You're seriously making me chase you all morning?")
      type_story_text("You turn. There's a young woman in the marketplace. She's after a chicken, trying to catch it. Her basket's turned over beside her, contents spilling.\n")
      type_story_text("The bird bolts. It weaves between two merchants and vanishes behind a wooden cart before she can grab it.\n")
      dialogue("Lady"," Wonderful. Just wonderful.")
      type_story_text("She looks up. Sees you watching her.\n")
      dialogue("Lady" , "What? Don't tell me you've never watched someone lose to a chicken before?")
      type_story_text("What do you say?\n")
      hero_response("Lady" ,"Can't say I have. Are you winning?" , "Need a hand?" , "I think the chicken is winning." )
      dialogue("Lady" , " Very funny. Go ahead. Enjoy the show.")
      type_story_text("She shakes her head, turning back to the bird.\n")
      type_story_text("More chasing. Eventually she corners it. Gets her hands on it. The chicken squawks, loud and indignant.\n")
      dialogue("Lady" , "There! That wasn't so hard, was it?")
      dialogue("Lady" , "Don't you start with me.")
      type_story_text("She carries it back to the basket. That's when she notices one of the apples. It's rolled across the ground, stopping near your feet.\n")
      dialogue("Lady" , "Would you mind passing me that?")
      type_story_text("You pick it up. Hand it over.\n")
      dialogue("Lady" , "Thank you. At least someone here understands cooperation")
      type_story_text("She puts the apple back and studies you. Really looks at you.\n")
      dialogue("Lady" , "I don't think I know you. Are you new?")
      type_story_text("What's your answer?\n")
      hero_response("Lady" , "Just passing through." , "I've recently arrived." , "Is it that obvious?")
      dialogue("Lady" , "A little obvious, yeah. Everyone knows everyone here. A new face stands out quickly.")
      type_story_text("She adjusts her basket. Settles it against her arm.\n")
      dialogue("Lady" , "I'm Elena, by the way.")
      type_story_text("What do you tell her?\n")
      hero_response("Elena" , f"Nice to meet you. I'm {hero_name}" , f"{hero_name}" ,  f"I suppose I should introduce myself too. I'm {hero_name}.")
      dialogue("Elena" , f"Well, nice to meet you, {hero_name}.")
      type_story_text("She glances at the basket and sighs.\n")
      dialogue("Elena" , "I was supposed to deliver these to the baker ten minutes ago. At this point, he'll probably assume I've decided to keep them for myself.")
      type_story_text("How do you respond?\n")
      hero_response("Elena" , "Sounds like you've had a busy morning." , "Perhaps you should leave the chicken at home next time." , "I hope the rest of your day goes better.")
      dialogue("Elena" , " You have no idea")
      type_story_text("She laughs. It's quiet but genuine.\n")
      dialogue("Elena" , "Though honestly, mornings here are usually quite peaceful. Today's just been unusually troublesome, I suppose.")
      type_story_text("She starts walking towards the baker's shop. Then she stops. Turns back to you.\n")
      dialogue("Elena" , "Anyway, welcome to Ashbourne. It's not much, but you'll adjust to it soon enough.")
      type_story_text("She pauses briefly.\n")
      dialogue("Elena" , "And if you see that chicken again, do me a favour. Pretend you didn't.\n")
      type_story_text("A playful smile crosses her face. She continues down the street.\n")
      type_story_text("You watch her go. She disappears into the crowd.\n")
      type_story_text("Strangely, you're smiling\n")
      type_story_text("The marketplace blurs now. Everything becomes quieter. The light fades gradually away.\n")
      type_story_text("Her voice reaches you one last time. It's distant, echoing\n")
      dialogue("Elena" , "That's where it all started, isn't it?")
      type_story_text("The memory dissolves.\n")
      type_story_text("Darkness takes over again.\n")
      act2()


def act2():
      global hero_name
      print("                               Act 2                                        ")
      type_story_text("The Visitor\n")
      time.sleep(5)
      type_story_text("Black.\n")
      type_story_text("The birdsong fades out. The warmth of the memory drains away, leaving a heavy, ringing silence\n")
      type_story_text("Then a sound cuts through it\n")
      type_story_text("KNOCK. KNOCK. KNOCK.\n")
      type_story_text("Your eyes blink open.\n")
      type_story_text("At first, you are confused. But then you recognise your surroundings , it is your kitchen and a drawer has come loose from its place. Knives and forks lie on the floor.\n")
      type_story_text("Your head aches. What has happened?\n")
      dialogue(f"{hero_name}" , "Where…?")
      type_story_text("Another knock shakes the front door\n")
      dialogue("Unknown voice" , "Anyone in there?")
      type_story_text("You grab the edge of the counter and haul yourself up. Whoever’s out there isn't leaving\n")
      dialogue("Unknown voice" , "I know you're awake. I saw the light.")
      type_story_text("You drag yourself to the door and pull it open.\n")
      type_story_text("An old woman is standing on the step. Long cloak, frayed at the hem. A gnarled wooden staff in one hand.\n")
      type_story_text("Her eyes flick past your shoulder, scanning the room, before landing squarely on your face.\n")
      dialogue("Old Woman" , "Good. You're up.")
      type_story_text("Your Response\n")
      hero_response("Old Woman" , "Who are you?" , "What do you want?" , "Are you the one who attacked me?")
      game_characters_response("Old Woman" , "Somebody who knows a hell of a lot more about what just happened here than you do. Guessing you've got plenty of questions" , "Same thing I could ask about the state you're in. Looks like you had a rough night—though I suppose that's not really the point right now." , "No, boy. If I wanted you dead, I wouldn't have waited for you to wake up. Whatever came in here last night wanted something a lot more important than your life.")
      type_story_text("She cranes her neck, peering deeper into the dark house.\n")
      dialogue("Old Woman" , "Can I come in? I'm guessing you have a lot of questions.")
      type_story_text("Your Response\n")
      hero_response("Old Woman" , "Fine. Come in." , "I don't even know you. Why should I trust you?" , "Just spit it out.")
      game_characters_response("Old Woman" , "Appreciate it. I won't stay longer than I have to." , "Smart. You shouldn't trust strangers. Still, I think you'll find we want the same thing." , "Straight to business, then. Fair enough.")
      type_story_text("She steps inside and takes a slow look around.\n")
      type_story_text("Her gaze stops on the wrecked kitchen.\n")
      dialogue("Old Woman" , "So it happened here.")
      dialogue(hero_name , "What happened?")
      dialogue("Old Woman" , "Tell me what you remember first")





               
def the_forgotten_village():
            global hero_name , hero_response_
            type_story_text('''As you enter the Village you will notice some of the locals stopping to look at you. One of the older members of the village will come up to you and look at you inquisitively.''')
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

