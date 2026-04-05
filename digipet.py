pet_name = (input("what do you want to name your digipet?"))
print(pet_name)
 
def digipet():


    #stats (the starting point)

    Hunger: 5
    Boredom : 5
    Energy :   5 
    is_alive = True

    print(f"welcome to the world,{pet_name}!")
    while is_alive == True:
        print(f"{pet_name} is hungry {Hunger}, bored {Boredom}, and tired {Energy}")

    # action math 
    #passive time : HEX gets hungrier, more bored, and more tired as time passes  
       

        choice =  input("what do you want to do?")
        print(f"1. feed {pet_name}")
        print(f"2. play with {pet_name}")
        print(f"3. put {pet_name} to sleep")
    if choice == "1":
        print(f"you fed {pet_name}") 
    elif choice =="2":
        Boredom -=3 #play
        print(f"you played with {pet_name}")
    elif choice == "3":
        Energy -= 5 # sleep
        print(f"you put {pet_name} to sleep")
        #death 
    if Hunger >= 10:
        print(f"{pet_name} has starved to death")
        is_alive = False
digipet()