#start with a balance of 1000 dollars
balance = 1000
running = True
while running == True:
    print(f"your balance is {balance}")
    choice = input("what do you want to do? 1. deposit 2. withdraw 3. quit")
    if choice == "1":
        amount = int(input("how much do you want to deposit?"))
        if amount > 0:
            balance += amount
            print(f"you deposited {amount}")
        else:
            print("deposit amount must be positive")
    elif choice == "2":
        amount = int(input("how much do you want to withdraw?"))
        if amount > 0 and amount <= balance:
            balance -= amount
            print(f"you withdrew {amount}")
        else:
            print("you don't have enough money to withdraw that amount")
    elif choice == "3":
        print("goodbye!")
        running = False

