
gold = 100
print("You have", gold, "Gold")
catalogue = ["Sword", "Chestplate","Helmet","Boots","Shield"]
cataloguePrice = {
    "Sword" : 20,
    "Chestplate" : 50,
    "Helmet" : 20,
    "Boots" : 10,
    "Shield" : 30,
}
print(catalogue)
print("Pick what you want to buy, 1 to 5, only one item at a time.")
selection = int(input())

if selection == 1 :
    print("That would be", cataloguePrice["Sword"])
    print("Would you like to buy it ? (y/n)")
    buy = str(input())
    if buy  == "y" or "yes" :
     gold -= 20
     print("You bought a sword")
     print("You now have", gold,"Gold")
    else : 
     print("Alright, thanks for stopping by")
elif selection == 2 :
    print("That would be", cataloguePrice["Chestplate"])
    print("Would you like to buy it ? (y/n)")
    buy = str(input())
    if buy  == "y" or "yes" :
     gold -= 50
     print("You bought a chestplate")
     print("You now have", gold,"Gold")
    else : 
     print("Alright, thanks for stopping by")
elif selection == 3 :
    print("That would be", cataloguePrice["Helmet"])
    print("Would you like to buy it ? (y/n)")
    buy = str(input())
    if buy  == "y" or "yes" :
     gold -= 20
     print("You bought a helmet")
     print("You now have", gold,"Gold")
    else : 
     print("Alright, thanks for stopping by")
elif selection == 4 :
    print("That would be", cataloguePrice["Boots"])
    print("Would you like to buy it ? (y/n)")
    buy = str(input())
    if buy  == "y" or "yes" :
     gold -= 10
     print("You bought some boots")
     print("You now have", gold,"Gold")
    else : 
     print("Alright, thanks for stopping by")
elif selection == 5 :
    print("That would be", cataloguePrice["Shield"])
    print("Would you like to buy it ? (y/n)")
    buy = str(input())
    if buy  == "y" or "yes" :
     gold -= 30
     print("You bought a shield")
     print("You now have", gold,"Gold")
    else : 
     print("Alright, thanks for stopping by")
else :
    print("Looks like thats not available yet")