def celTFar(Cel):
    Farenheit = float(Cel*(9/5)+32)
    return Farenheit#Funktion och formel för att göra celsius till farenheit

def FarTCel(far):#Funktion för att göra farenheit till celsius
    celsius = float((far - 32) * 5/9)
    return celsius

while True:#Meny för alternativen
    print("\n[1] C till F")
    print("[2] F till C")
    print("[0] Avsluta")
    meny = int(input(":"))


    if meny == 1:#Om meny 1 
        Cel = int(input("Hur många grader celsius är det?: "))#frågar om celsius
        Farenheit = celTFar(Cel)#kallar på funktionen
        print(Cel,"grader celsius i farenheit är", Farenheit,"grader")#ger svar

    elif meny == 2:#om meny 2
        far = int(input("Ange hur många grader farenheit det är: "))#frågar om farenheit
        celsius = FarTCel(far)#kallar på funktionen
        print(far,"grader farenheit i celsius är", celsius,"grader")#ger svar


    elif meny == 0:#Om 0 avslutar programmet
        break

    else:
        print("Ogiltigt alternativ")#om annat number skrivs så printas ogiltigt alternativ