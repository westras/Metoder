import math#Importar math for kvadratroten
def addition(Tal1, Tal2):#funktion för plus
    return Tal1 + Tal2

def subtraktion(Tal1, Tal2):#Alla funktioner är samma bara med +-*/ etc
    return Tal1 - Tal2

def Multiplikation(Tal1, Tal2):
    return Tal1 * Tal2

def Division(Tal1, Tal2):
    return Tal1 / Tal2

def Potenser(Tal1,Tal2):
    return Tal1**Tal2

def kvadratrot(Tal1):
    return math.sqrt(Tal1)#använder math.sqrt för att få kvadratroten

while True:#Meny för alternativen
    print("[A]ddition")
    print("[S]ubtration")
    print("[M]ultiplikation")
    print("[D]ivision")
    print("[P]otenser")
    print("[K]vadratroten")
    print("[Q]avsluta")
    meny = (input(":"))


    if meny.upper() == "A":#om A
        Tal1 = int(input("Vad är ditt första tal?: "))#tas första talet
        Tal2 = int(input("Vad är ditt andra tal?: "))#Och andra talet
        plus = addition(Tal1,Tal2)#använder funktionen
        print("Ditt nya tal är: ",plus)#ger svaret
#Samma grej görs för alla de olika meny valen så jag kommer inte förklara alla
    elif meny.upper() == "S":
        Tal1 = int(input("Vad är ditt första tal?: "))
        Tal2 = int(input("Vad är ditt andra tal?: "))
        Subtraktion = subtraktion(Tal1,Tal2)
        print("Ditt nya tal är: ",Subtraktion)

    elif meny.upper() == "M":
        Tal1 = int(input("Vad är ditt första tal?: "))
        Tal2 = int(input("Vad är ditt andra tal?: "))
        Multiplikationen = Multiplikation(Tal1,Tal2)
        print("Ditt nya tal är: ",Multiplikationen)

    elif meny.upper() == "D":
        Tal1 = int(input("Vad är ditt första tal?: "))
        Tal2 = int(input("Vad är ditt andra tal?: "))
        Divisionen = Division(Tal1,Tal2)
        print("Ditt nya tal är: ",Divisionen)
    
    elif meny.upper() == "Q":
       break

    elif meny.upper() == "P":
        Tal1 = int(input("Vad är ditt första tal?: "))
        Tal2 = int(input("Vad är din potens?: "))
        upphöjt = Potenser(Tal1,Tal2)
        print("Ditt nya tal är: ",upphöjt)

    elif meny.upper() == "K":
        Tal1 = int(input("Vilket tal vill du ta kvadratroten ur?: "))
        kvadrat = kvadratrot(Tal1)
        print("Ditt nya tal är: ",kvadrat)