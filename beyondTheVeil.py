import time
import sys

#Main Variables
hero_name = ''
#Main Functions
def type_story_text(text):
    for i in text :
        sys.stdout.write(i)
        sys.stdout.flush()
        time.sleep(0.05)

    time.sleep(2)
    return text 



def hero_dialoge(dialoge):
     print(f"{hero_name} : " , end="")
     type_story_text(dialoge)
     time.sleep(1)




def starting_menu():
     global hero_name
     if hero_name =='':
          type_story_text("Hi , You're New here ")
          type_story_text('Please tell us your name , Hero')
          hero_name = input("   : ")
          try : 
                while True :
                    type_story_text(f"Choose what you want to do , {hero_name} \t")
                    print(""" 1. Start your adventure   2. Leave""")
                    user_input = int(input(""))
                    if  user_input == 1:
                         type_story_text("Starting your Adventure...")
                         introduction()
                    elif user_input == 2:
                         type_story_text("Leaving..")
                         sys.exit()
                    else :
                         print(f"{hero_name} , Please enter 1 or 2")

          except :
               print(f"{hero_name} , Please enter 1 or 2")
               
def introduction():
            global hero_name
            type_story_text('''As you enter the Village you will notice some of the locals stopping to look at you. One of the older members of the village will come up to you and look at you inquisitively.
''')
            time.sleep(3)
            print("Villager : " , end="")
            type_story_text('''Hmmm, a stranger! I don’t think I’ve met you before around here. What’s your name?\n''')

            print(f'''Your Respons : 
            1. My name is {hero_name}.
            2. What's it to you
            3. Just call me a traveller ''')
            while True :
                 try :
                      user_input = int(input(" "))
                      if user_input == 1:
                        hero_dialoge(f"My name is {hero_name}")
                        
                      elif user_input == 2:
                           hero_dialoge("What's it to you")

                      elif user_input == 3:
                           hero_dialoge("Just call me a Traveller")

                      else :
                           print("Edmund: That doesn’t make much sense, traveller. Pick your words carefully.")
                 except ValueError :
                      print("Edmund: That doesn’t make much sense, traveller. Pick your words carefully.")




starting_menu()

