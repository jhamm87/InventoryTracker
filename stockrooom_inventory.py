#Stockroom Inventory Tracker

#This part displays
##The menu for the user
sr_inventory={"Part Number":"In Stock"}
print("Stockroom Inventory Tracker Menu\n")
print("Log\nView")

appmode = input("What would you like to do?\n", ).upper()
try:
    if appmode == "LOG":
        addnew = True
        while addnew == True:
            newpn = input("Enter Part Number: ", )
            newis = int(input("Enter Quantity: ", ))
            sr_inventory[newpn] = newis
            print("Entry Added!")
            print(sr_inventory)
            contlog = input("Would you like to log another inventory?\n", ).upper()
            if contlog == "YES":
                addnew == True
            else:
                break
    elif appmode == "VIEW":
        print(sr_inventory)
except:
    print("Please Select A Menu Option.")