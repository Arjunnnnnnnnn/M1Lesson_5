cp=float(input("What price did you but the oranges for? "))
sp=float(input("What price did you sell them for?"))
if cp>sp:
    print("You have faced a loss of", cp-sp,"rupees!")
else:
    print("You have had a profit of", sp-cp,"rupees!")