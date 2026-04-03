class Morze:
    def __init__(self):
        self.szotar = {}
        self.szotar2 = {}
        self.morzeszoveg = ""
        self.dekodoltszoveg = ""



    def morzeabc(self, filenev):
        """
        2. feladat. Beolvassa és letárolja a morzeabc-t.
        """
        with open(filenev, "r", encoding="utf-8") as abc:
            abc.readline()
            for i in abc.readlines():
                kulcs, ertek = i.strip().split("\t")
                self.szotar[ertek] = kulcs
                self.szotar2[kulcs] = ertek

    def karakterekszama(self):
        """
        3. feladat: morzeabc karakterekszama.
        """
        print(f"3. feladat: A morze abc {len(self.szotar)} db karakter kódját tartalmazza.")


    def karakterdekodolo(self):
        """
        4. feladat: bennevan e a karakter.
        """
        print("4. feladat")
        karakter = input("Kérek egy karaktert: ")
        if karakter in self.szotar2.keys():
            print(f"A {karakter} karakter morze kódja: {self.szotar2[karakter]}")

        else:        
            print("Nem található a kódtárban ilyen karakter!")


    def morzeszovegbeolvas(self, filenev):
        """5. feladat"""
        with open(filenev, "r", encoding="utf-8") as file:
            self.morzeszoveg = "".join( sor.replace(";", "   ---...   ") for sor in file.readlines())



    def Morze2Szöveg(self, szoveg):
        "6. feladat: dekodol"
        foszoveg = ""
        for szoveg in szoveg.split("\n"):
            mondat = ""
            for szo in szoveg.replace(";", "   ---...   ").strip().split("       "):
                alszo = ""
                for karakter in szo.strip().split("   "):
                    if len(karakter.strip()) > 0:
                        alszo += self.szotar[karakter.strip()]
                mondat += alszo + " "
            mondat += "\n"
            foszoveg += mondat
        return foszoveg.strip()
    
    def elsoidezet(self):
        """7. feladat"""
        print(f"7. feladat: Az első idézet szerzője: {self.Morze2Szöveg(self.morzeszoveg.split("\n")[0]).split(":")[0]}")



    def leghosszabbidezet(self):
        """8. feladat"""
        szerzo = ""
        idezet = ""
        for i in self.dekodoltszoveg.split("\n"):
            if ":" in i:
                szerzo, idezet = i.split(":")
        print(f"8. feladat: A leghosszabb idézet szerzője és az idézet: {szerzo}: {idezet}")

    def arisztotelesz(self):
        """
        9. feladat: Arisztotelész idézetei
        """
        print("9. feladat: Arisztotelész idézetei: ")
        for i in self.dekodoltszoveg.split("\n"):
            if "ARISZTOTELÉSZ" in i:
                print(f"\t- {i.split(":")[1]}")

    def dekodol(self, filenev):
        """10. feladat: Dekódolja utána kiiratja a morzeszöveget"""
        with open(filenev, "w", encoding="utf-8") as kimenet:
            kimentes = self.Morze2Szöveg(self.morzeszoveg)
            self.dekodoltszoveg += kimentes
            kimenet.write(kimentes)
            

teszt = Morze()
teszt.morzeabc("morzeabc.txt")#jó, 2 feladat
teszt.karakterekszama()#jó, 3 feladat
teszt.karakterdekodolo()#jó, 4 feladat
teszt.morzeszovegbeolvas("morze.txt")#jó, 5 feladat
teszt.dekodol("forditas.txt") #jó, 10 feladat
teszt.elsoidezet() #jó, 7 feladat
teszt.leghosszabbidezet() #jó, 8 feladat
teszt.arisztotelesz() #jó, 9 feladat
