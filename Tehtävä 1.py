#Ohjelma, joka kysyy arpakuutioiden määrän ja laskee summan näiden tuloksesta
import random
summa = 0
a = int(input("Mikä on arpakuutioiden määrä?"))
for i in range(a):
    luku = random.randint(1,6)
    summa = summa + luku
print(f"Arvan summa on {summa}")