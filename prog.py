authorized_users = ["admin", "gemini",]
correct_password = "1234"

def start_vault():
    access = False
    while access == False:
        name = input("ENTER USERNAME")

        if name in authorized_users:
            #gate 2 only happens when gate 1 is passed
            password =  input(" enter 4 digit pin :")
            if password == correct_password:
                print(" double lock disengaged. WELCOME.")
                access = True
            else:
                    print(" WRONG PIN! ENTRY DENIED")
                    #-----------------------------
        else:
                        print("unknown user.")
start_vault()