#2
"""listaNumere = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for i in listaNumere:
    print(i)
#1
dictionar = {
    "Baie": ["cada", "sampon", "perdea"],
    "Bucatarie": ["tel", "lingura", "mixer"],
    "Dormitor": ["pat", "patura", "perna"]
}
for key in dictionar:
    for value in list(dictionar[key]):
        print (value)"""

#3
"""propozitie = "exemplu"
dictionarRezultat = {}
for i in propozitie:
    if i in dictionarRezultat:
        dictionarRezultat[i] += 1
    else:
        dictionarRezultat[i] = 1
print(dictionarRezultat)"""

#4
"""def adunare(x, y):
    rezultat = x+y
    print(rezultat)

adunare(5, 10)"""

#5
"""listainformatii = [{"Nrpersoana":0, "inaltime":150}, {"Nrpersoana":1, "inaltime":165}, {"Nrpersoana":2, "inaltime":180}]
for dictionar in listainformatii:
    print (dictionar.get("inaltime"))  

for dictionar in listainformatii:
    dictionar["inaltime"]=170
    print(dictionar["inaltime"])"""

#6
"""string = "asrdfgvhefgAGUGBLbx"
literacautata = input ("selecteaza o litera:")

1. i=0
x=0
while x==0:
    if string[i]== literacautata:
        print ("Litera este", literacautata, "aflandu-se pe pozitia", i)
        x= 1
    else:
        i=i+1
        
2. for i, litera in enumerate(string):
    if litera == literacautata:
        print (f"Litera'{literacautata}' se afla pe pozitia {i}")"""

#7
"""dictionarulinventar = {
    "coif": "",
    "armura": "",
    "pantaloni": "",
    "bocanci": ""
}
def puneitem(pozitie, item):
    dictionarulinventar[pozitie] = (item)

def dajositem(pozitie, item):
    dictionarulinventar[pozitie]= " "

puneitem("coif", "aur")
puneitem("armura", "pantaloni")
dajositem("coif", "aur")
print(dictionarulinventar)"""

#10?
"""r = range (1,10)
listadeliste = [list(r[i:i+3]) for i in range(0,len(r),3)]
print (listadeliste)"""

"""lista_temporara = list()
lista_mare = list()
contor = 0
for numar in range(1, 100):
    if contor < 3:
        lista_temporara.append(numar)
        contor += 1
    else:
        contor = 0
        lista_mare.append(lista_temporara)
        lista_temporara = list()
        lista_temporara.append(numar)
        contor += 1
lista_mare.append(lista_temporara)

print(contor)
print(lista_temporara)
print(lista_mare)
"""
#11
"""x1, x2= 0, 1
print (x1)
print (x2)

for_in range (18):
    x1, x2= x2, x1+ x2
    print (x2)"""
#12
"""sumafinala = 0
def suma (x, y):
    return x +y

for i in range (0,50):
    if i % 3 == 0:
        sumafinala = suma (sumafinala,i)

print (sumafinala)"""

#13
"""def ariadreptunghi (lungime, latime= 20):
    print ("Aria este", lungime * latime)

ariadreptunghi (30, 20)"""

#14
"""def perimetruldreptunghi (lungime, latime=20):
    print ("Perimetrul este", (lungime +latime)*2)

perimetruldreptunghi (30, 20)"""

#15&16
"""class Carte:
    def __init__(self, titlu, pagini):
        self.titlu = titlu
        self.pagini = pagini

class Om:
    def __init__(self, inaltime, nume, varsta, carti_citite=0, pagini_citite=0):
       self.inaltime = inaltime
       self.nume = nume
       self.varsta = varsta
       self.carti_citite = carti_citite
       self.pagini_citite = pagini_citite

    def dormit (self, ore):
        print (f"{self.nume} doarme '{ore}' ore")

    def citit (self, crt):
        #print (f"{self.nume} citeste cartea '{carte}'")
        # print(f"Titlul cartii este: {carte.titlu}")
        print (f"{self.nume} citeste cartea {crt.titlu}, cu {crt.pagini} pagini")
        self.carti_citite +=1
        self.pagini_citite +=crt.pagini

    def danseaza (self, stil):
        print (f"{self.nume} danseaza '{stil}'")

carte1 = Carte("when in rome", 50)
carte2 = Carte("Shinning", 75)
om1 = Om(150, "Adriana", 22, 2, 0)
om1.citit (carte1)
print (f"{om1.nume} a citit {om1.pagini_citite} pagini citite")
"""

#17
"""class Bidon:
   def __init__ (self, litri_disponibili=0, litri_continuti=0):
         self.litri_disponibili = litri_disponibili
         self.litri_continuti = litri_continuti

   def adauga_apa (self, litri_adaugati):
         if litri_adaugati <= (self.litri_disponibili - self.litri_continuti):
             self.litri_continuti += litri_adaugati
         else:
             print("Bidonul este plin, nu se mai poate pune apa in el")
   def scoate_apa (self, litri_de_scos):
         if litri_de_scos <= self.litri_continuti:
             self.litri_continuti -= litri_de_scos
         else:
             print("Bidonul este deja gol, nu se mai poate scoate apa din el")

bidon1 = Bidon (100,0)
bidon1.adauga_apa(30)
bidon1.scoate_apa(20)
print (bidon1.litri_continuti)"""

#18
"""class Portofel:
    def __init__(self, bani:dict):
        self.bani = bani
        self.total = sum(bani.values())
    def transfer (self, toWallet, coin, howMuch):
        if howMuch<0:
            print ("Nu se pot transfera sume negative in portofelul digital")
        else:
            if coin in self.bani and self.bani[coin] >= howMuch:
                if coin not in toWallet.bani:
                    toWallet.bani[coin] = 0
                self.bani[coin] -= howMuch
                toWallet.bani[coin] += howMuch
            else:
                print("Fonduri insuficiente")
            if howMuch<0:
                print ("Nu se pot transfera sume negative in portofelul digital")
bani1 = {
    "lei": 200,
    "euro": 50,
    "dolari": 100
}
bani2 = {
    "lei": 200,
    "dolari": 100
}
portofel1 = Portofel(bani1)
portofel2 = Portofel(bani2)
portofel1.transfer(portofel2, "euro", 10)
print (portofel2.bani)
print (portofel1.bani)"""

#1 (Inetum)???
"""input1="teste"
input2="teae"
#returneaza "e2t1"

varianta 2

# construim frecvențele
f1 = {litera: input1.count(litera) for litera in set(input1)} #set(input) transforma in set de litere unice
f2 = {litera: input2.count(litera) for litera in set(input2)}

# string final: litere comune sortate descrescător după frecvență
rezultat = ''.join(
    f"{litera}{min(f1[litera], f2[litera])}"
    for litera, _ in sorted(
        ((litera, min(f1[litera], f2[litera])) for litera in f1 if litera in f2),
        key=lambda x: x[1], reverse=True
    )
)


varianta1

f1 = {}
f2 ={}
lista_final=[]

for litera in input1:
    f1[litera] = f1.get(litera, 0) + 1
for litera in input2:
    f2[litera] = f2.get(litera, 0) + 1

for litera in f1:
    if litera in f2:
        frec_comuna = min(f1[litera], f2[litera])
        lista_final.append((litera, frec_comuna))

lista_final.sort(key=lambda x: x[1], reverse=True)
string=""
for litera, frec in lista_final:
    string += f"{litera}{frec}"
print (string)"""

#leetcode_arraysum
"""class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        for i in range (1, len(nums)):
            nums[i] += nums[i-1]
        print (nums)
Solution().runningSum([1,2,3,4])"""

#Richest_man
"""class Solution:
    def maximumWealth(self, accounts: List[List[int]]) -> int:
        max_wealth = 0

        for acc in accounts:
            max_wealth = max(max_wealth, sum(acc))

        print (max_wealth)
#exemplu input [[1,2,3],[4,5,6]]"""

#cuvantul magazine sa se poata face din ransomnote

"""1. 
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        for litera in ransomNote:
            for litera2 in magazine:
                if litera2 == litera:
                    magazine = magazine.replace(litera, "")
                else:
                    return False
        return True"""
"""2. from collections import Counter
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        magazine_count = Counter(magazine)
        for letter in ransomNote:
            if magazine_count.get(letter, 0) == 0:
                return False
            magazine_count [letter] -= 1
        return True
Solution().canConstruct("aabb","cccc")"""

#magazin&produse
'''import json
class Magazin:
    def __init__(self, inventar:dict):
        self.inventar=inventar
        self.lista_coduri_produse = list()
        self.__ia_lista_coduri_produse__()
    
    def __ia_lista_coduri_produse__(self):
        for pr in inventar["produse"]:
            self.lista_coduri_produse.append(pr["cod_produs"])
    
    def adauga_produs (self, produs:dict):
        """
        Metoda asta adauga produs in invetar
        :param produs: dict - Dictionarul de produs. Exemplu: {
            "nume_produs": "faina",
            "cod_produs": 1,
            "cantitate": 3,
            "pret": 10
        } 
        :return: None 
        """
        
        if produs["cod_produs"] not in self.lista_coduri_produse:
            self.inventar["produse"].append(produs)
            self.update_json()
            self.__ia_lista_coduri_produse__()
        else:
            print("Produsul exista deja in stock")
        
    def modifica_pret (self, produs_cautat_cod:int, pret_nou:int):
        """
        Metoda folosita pentru a modifica pretul unui produs
        :param produs_cautat_cod: 
        :param pret_nou: 
        :return: 
        """
        for pr in self.inventar["produse"]:
            if pr["cod_produs"] == produs_cautat_cod:
                if pret_nou <0:
                    print ("Nu se poate adauga pret negativ")
                else:
                    pr["cantitate"] = pret_nou

        self.update_json()
            
    def update_json(self):
        json.dump(self.inventar, open("inventar.json", "w"), indent=4)

    def adauga_cantitate (self, produs_cautat_cod:int, cant_nou:int):
        for pr in self.inventar["produse"]:
            if pr["cod_produs"] == produs_cautat_cod:
                if cant_nou <0:
                    print ("Nu se poate adauga cantitate negativa")
                else:
                    pr["cantitate"] += cant_nou
        self.update_json()

    def updateaza_inventar(self, produs_cautat_cod:int, produs_nou:str, cantitate_noua:int, pret_nou:int, cod_produs_nou:int):
        for pr in self.inventar["produse"]:
            if pr["cod_produs"] == produs_cautat_cod:
                pr ["nume_produs"] = produs_nou
                pr ["cod_produs"] = cod_produs_nou
                pr ["cantitate"] = cantitate_noua
                pr ["pret"] = pret_nou

    def vanzare (self, produs_cautat_cod:int, cant_vanduta: int):
        for pr in self.inventar["produse"]:
            if pr["cod_produs"] == produs_cautat_cod:

                pr["cantitate"] -= cant_vanduta



inventar = json.load(open("inventar.json"))
mag1 = Magazin(inventar=inventar)
mag1.adauga_produs(inventar["produse"])'''



















