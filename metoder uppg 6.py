ålder= int(input("skriv din ålder: "))#Först anges åldern

def är_myndig(ålder):#Sen skapas en funktion för variablen ålder
    if ålder>=18:#Gör en if för åldern i jämförelse med myndig ålder
        return True#om det stämmer blir det true
    else:
        return False#om personen är minder årig blir det false

if True:
    print("Du är myndig")#Om åldern var över 18 eller exact 18 så var det true och då printas "du är myndig"
else:
    print("Du är inte myndig")#Annars printas du är inte myndig

är_myndig(ålder)#Argumentet skickas till parametern
