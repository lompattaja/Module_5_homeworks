#Ohjelma, joka tekee listan, ja kysyy siihen lukuja
#Järjestetään 5 lukua suuruus järjestykseen listasta.
luvut = []
print("syötä lukuja yksi kerrallaan. Lopeta syöttämällä tyhjä rivi")
while True:
    syote = input("syötä luku:")
    if syote == "":
        break
    try:
        luku = float(syote)
        luvut.append(luku)
    except ValueError:
        print("virheellinen syöte")
if len(luvut) >= 5:
    luvut.sort(reverse=True)
    print("viisi suurinta lukua olivat:")
    for i in range(5):
        print(luvut[i])
else:
    print("syötit alle 5 lukua")
    if len(luvut) > 0:
        luvut.sort(reverse=True)
        print("Kaikki syöttämäsi luvut suuruus järjestyksessä")
        for luku in luvut:
            print(luku)
