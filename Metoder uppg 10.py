def lån_intresse(lånebelopp,ränta):#Två variabler i funktionen, en för lånebelopp och en för räntan
    return print(lånebelopp * ränta/100)#Sen tar man lånebeloppet gånger räntan dela på hundra så får man hur mycket räntan blir i pengar sen returnas det

def amortering(lånebelopp,år):#funktion för amortering
    return print(lånebelopp/år)#Belopp delat på år returneras

while True:#meny i while loop
    print("[R]änta")
    print("[A]mortering")
    print("[S]top")
    val = (input(":"))
    
    
    if val.upper() == "R":
        lånebelopp = int(input("Hur mycket är lånet?: "))#input för lånebelopp
        ränta = int(input("vad är intresset på lånet?: "))#input för ränta
        lån_intresse(lånebelopp,ränta)#Funktionen med de två variablerna
    
    elif val.upper() == "A":
        lånebelopp = int(input("Hur mycket är lånet?: "))#input för lånebelopp
        år = int(input("Hur många år ska lånet amorteras på?: "))#input för antal år
        amortering(lånebelopp,år)#funktionen

    elif val.upper() == "S":
        break

    else:
        print("Ogiltigt alternativ")#om inget av S A eller R printas detta