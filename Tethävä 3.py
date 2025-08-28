#Ohjelma, joka kysyy käyttäjältä numeron ja kertoo, onko se alkuluku
#Googlem mukaan tarvitsen Math kirjastoa ja en keksinyt muuta ratkaisua
import math
def onko_alkuluku(luku):
    if luku <=1:
        return False
    for i in range(2, int(math.sqrt(luku))+1):
        if luku % i == 0:
            return False
    #Jos jaollisuus tarkistus menee läpi, luku on alkuluku.
    return True
while True:
    syote = input("syötä kokonaisluku")
    try:
        numero = int(syote)
        if onko_alkuluku(numero):
            print(f"Annettu luku {numero} on alkuluku")
        else:
            print("annettu luku ei ole alkuluku")
    except ValueError:
        print("virheellinen syöte")
#Ohjelma on kaukana täydellisestä. Tähän voisi lisätä vielä mahdollisuuden
#Sulkea ohjelma jollain syötteellä.