def antal_tecken(mening):
    meningmening = int(len(mening))
    splitmening = mening.split(" ")
    mellanrum = int(len(splitmening)-1)
    tecken = print(meningmening - mellanrum)
    return tecken

mening =input("Skriv din mening: ")
antal_tecken(mening)